"""体育馆三段屋盖。XY 与全校一致。照片反求的标高为相对铺装基准的近似值。
东立面使用展开坐标，沿路向北为横向正，向西进入房间为进深正。
只给可见门窗和架空位置留进深，未把轮廓反推为室内平面。
"""
from fieldtools15 import *
Z=7.8
S=Frame(143.68,0,Z,90)
M=Frame(144.917,0,Z,90)
N=Frame(141.867,0,Z,90)
W=Frame(0,0,Z)
T=-54.059
F=S.sub(T,0)
Y=27.249
LOW=-77.484
END=109.708
STEP=101.224
CORNER=30.227
CUT=-25.391
AT=1.006
BT=1.295
PARK='F083 F084 F085'
STAIR='F079 F080 F081 F082'
SHELL='F079 F080 F082 F083 F084 F085 F086 F087 N08_14 P22_24 P21_20 I01'
GAP='以墙角、重复构件和门宽作相对尺度，未实测'
palette.update(dict(
 wall20='dedbd3',wallHigh20='e7e4de',wallJoint20='b0a99f',sill20='e8e7e1',shade20='767a7f',shadow20='383b42',
 slope20='969d63',grass20='979859',sedge20='989451',yellow20='c99944',gymgrey20='a49f98',gymstone20='9e9891',
 edge20='aeb1af',ramp20='60836f',ramp2_20='4a775d',ramp3_20='345342',tread20='b9b6ae',steel20='9ba3a3',
 canopy20='a8bbb3',canopy2_20='c4cfc3',awning20='a9beb3',joint20='65727b',metal20='8d9798',base20='545e62',
 roof20='849faa',roof2_20='92abb6',soffit20='b2bcb8',lip20='c4cdc6',flashing20='d3dad4',sky20='a9b9b5',
 strip20='465b70',edgeglass20='5d747e',green20='98b8b1',greenLight20='acc4bb',ledger20='9aaca8',
 vent20='554b43',vent2_20='786f60',slot20='271f1b',band20='dddcd7',night20='191b1f',glassGY20='3f5263',
 glassGY2_20='293c50',glassGY3_20='233342',glassGY4_20='233138',patina20='606a66',light20='b7c3c0',
 dark20='242629',darkMesh20='34383b',gymgate20='666b68',gympost20='858988',door20='535c67',aluminium20='acada4',
 gymSign20='2ca3ba',gymBlue20='29519b',warning20='cba731',fitness20='e5ebed',brand20='f7f5ea',shell20='bfbcb2',
 orb20='faf7dd',handrail20='838580',concrete20='cac9c3',drip20='6c7876',amber20='916931',flush20='a39f96',
 standTile20='d6d6cf',stepRed20='884a45',redTop20='b16052',redLip20='c7826e',field20='324f39',fieldEdge20='345036'))
def tilemap():
    # 较细的方砖走向随墙面转折。仅控制渲染的远近反射与凹槽，不附带照片。
    for k in ('wall20','wallHigh20','standTile20'):
        if k not in materials:continue
        mat0=materials[k];tree=mat0.node_tree;n=tree.nodes;link=tree.links.new
        b=n.get('Principled BSDF')
        geo=n.new('ShaderNodeNewGeometry');geo.location=(-1470,-180)
        split=n.new('ShaderNodeSeparateXYZ');split.location=(-1260,-180)
        link(geo.outputs['Position'],split.inputs[0])
        def calc(op,a,b,x,y):
            node=n.new('ShaderNodeMath');node.operation=op;node.location=x,y
            for i,p in enumerate((a,b)):
                if isinstance(p,(int,float)):node.inputs[i].default_value=p
                else:link(p,node.inputs[i])
            return node.outputs[0]
        # 墙砖只在竖向面使用。坐标沿每个正交立面连续。
        masks=[]
        for i,v in enumerate((calc('ADD',split.outputs[0],split.outputs[1],-1090,140),split.outputs[2])):
            u=calc('MULTIPLY',v,(5.184,8.719)[i] if k!='standTile20' else (4.38,10.62)[i],-910,235-302*i)
            a=calc('PINGPONG',u,.5,-730,235-302*i)
            masks.append(calc('MINIMUM',calc('MULTIPLY',a,24.-7*i,-570,235-302*i),1.,-399,235-302*i))
        mask=calc('MINIMUM',*masks,-238,62)
        mix=n.new('ShaderNodeMixRGB');mix.location=(-30,90);mix.inputs[1].default_value=rgbhex('afa99f');mix.inputs[2].default_value=mat0.diffuse_color
        link(mask,mix.inputs[0]);link(mix.outputs[0],b.inputs['Base Color'])
        bump=n.new('ShaderNodeBump');bump.location=(-43,-179);bump.inputs['Distance'].default_value=.002;bump.inputs['Strength'].default_value=.332
        link(mask,bump.inputs['Height']);link(bump.outputs[0],b.inputs['Normal'])
        b.location=(193,126);n.get('Material Output').location=(518,84)
    for k in ('handrail20','steel20','metal20','aluminium20','gympost20','base20','flashing20','edgeglass20','roof20','strip20','sky20'):
        if k in materials:
            b=materials[k].node_tree.nodes.get('Principled BSDF')
            b.inputs['Metallic'].default_value=.426
            b.inputs['Roughness'].default_value=.391
def wall(g,f,a,b,bot,top,depth,openings=(),m='wall20',v=0):
    """按洞口高度分切面墙，避免零厚盖片和被实体挡死的凹槽。"""
    breaks=sorted(set([bot,top]+[h for x,w,z,d in openings for h in (z,z+d) if bot<h<top]))
    for z,h in zip(breaks,breaks[1:]):
        start=a
        for x,w,low,high in sorted(openings):
            if z>=low+high-1.e-6 or h<=low+1.e-6:continue
            end=min(b,x-w/2)
            if end-start>.0002:f.box(g,(start+end)/2,v+depth/2,z,end-start,depth,h-z,m)
            start=max(start,x+w/2)
        if b-start>.0002:f.box(g,(start+b)/2,v+depth/2,z,b-start,depth,h-z,m)
def cap(g,f,pt,w=.073,h=.034,m='sill20'):
    x,z,d=pt;f.box(g,x,-.021,z-h,d+.11,w,h,m)
def framed(g,f,x,w,z,h,n=2,v=.172,k=1,m='glassGY20',frame='aluminium20',s=.048,sill=True):
    f.box(g,x,v+.003,z,w,.061,h,'glassGY3_20')
    for j in range(n):
        for i in range(k):
            f.box(g,x+(j+.5-n/2)*w/n,v-.042,z+i*h/k,w/n-.022,.022,h/k-.018,(m,'glassGY2_20',m)[(j+i)%3])
    for j in range(n+1):f.box(g,x+(j/n-.5)*(w-s),v-.049,z,s,.084,h,frame)
    for j in range(k+1):f.box(g,x,v-.05,z+(j/k)*(h-s),w,.091,s,frame)
    if sill:f.box(g,x,v/2-.026,z-.052,w+.116,v+.193,.056,'sill20')
def pipe(g,f,p,q,m='steel20',r=.027,n=7):
    f.rod(g,p,q,r,m,n)
def guard(g,f,line,h=.98,m='handrail20',gap=1.336,rods=3,rad=.027):
    for j,(p,q) in enumerate(zip(line,line[1:])):
        if dist(p,q)<.008:continue
        def at(t,d=0):return tuple(a+(b-a)*t+(d if i==2 else 0)for i,(a,b)in enumerate(zip(p,q)))
        for i in range(rods+1):
            d=h-i*(h-.177)/rods;pipe(g,f,at(0,d),at(1,d),m,rad if not i else .014)
        n=max(1,ceil(dist(p,q)/gap-.044))
        for i in range(int(j>0),n+1):
            pipe(g,f,at(i/n,-.027),at(i/n,h),m,rad*.851)
            f.cyl(g,*at(i/n,-.016),rad*1.895,.045,m,8)
def treads(g,f,x1,x2,v,width,z1,z2,n,m='tread20',drop=.15):
    d=abs(x2-x1)/n;rise=(z2-z1)/n
    for j in range(n):
        x=x1+(x2-x1)*(j+.5)/n;z=z1+rise*j
        f.box(g,x,v,z-drop,d+.002,width,drop+rise,'concrete20',m)
        f.box(g,x+(d/2-.041)*(1 if x2<x1 else -1),v,z+rise-.009,.04,width,.012,'metal20')
    f.beam(g,(x1,v,z1-.124),(x2,v,z2-.124),width+.062,.236,'wallHigh20')
def prismrail(g,sec1,sec2,m):
    """变截面，截面绕纵轴逆时针。"""
    i=len(g.v);n=len(sec1);g.v.extend(sec1);g.v.extend(sec2)
    g.face(range(i+n-1,i-1,-1),m);g.face(range(i+n,i+2*n),m)
    for j in range(n):
        a=i+j;b=i+(j+1)%n;g.face((a,b,b+n,a+n),m)
def zs(y):
    t=(y+80.615)/62.884
    return 22.149-.612*t+7.101*t*(1-t)
def zm(y):
    t=(y+27.82)/72.578
    return 26.921+.795*t-11.245*t*(1-t)
def zn(y):
    t=(y-37.924)/74.653
    return 20.414+1.112*t+7.143*t*(1-t)
def shape(g,x,y,w=0):
    return W.pt(x,y,w)
def roof(u,label,start,end,left,right,zf,thick,up,n=32):
    g=Mesh();t=Mesh();q=Mesh();dep=1.413;levels=(
        (-thick,dep,'canopy20'),(-1.395,.36,'canopy2_20'),(-.929,.302,'strip20'),
        (-.812,.244,'edgeglass20'),(-.334,.176,'lip20'),(-.301,.122,'joint20'),
        (-.046,.025,'flashing20'),(0,0,'sky20'))
    def profile(j,hi):
        z,d,_=levels[j]
        return lambda y:(right-d if hi else left+d, y, zf(y)+z)
    count=round((end-start)/1.53)
    def rect_at(y,j):
        z,d,_=levels[j];return left+d,right-d,z+zf(y)
    def line_at(y,dx):
        return [(left+dx,y,zf(y)-thick+.011),(left+dx,y,zf(y)-.069),(right-dx,y,zf(y)-.069),(right-dx,y,zf(y)-thick+.011)]
    def underside(y):
        return [W.pt(*p) for p in line_at(y,dep+.017)]
    for j in range(count):
        a=start+(end-start)*j/count;b=start+(end-start)*(j+1)/count
        # 厚跨内芯。侧面连续弧线由外包金属板独立收边。
        prismrail(g,underside(a),underside(b),'soffit20')
        W.quad(g,[(left,a,zf(a)),(right,a,zf(a)),(right,b,zf(b)),(left,b,zf(b))],'roof2_20' if j%6==1 else 'roof20')
        for s in (0,1):
            for k in range(1,len(levels)):
                top=profile(k,s);base=profile(k-1,s);pts=[base(a),base(b),top(b),top(a)]
                W.quad(g,pts if s else pts[::-1],levels[k-1][2])
                if j:
                    W.beam(t,base(a),top(a),.019,.024,'joint20' if k in (3,4,6) else 'metal20')
        for k in range(n):
            x=left+(k+.5)*(right-left)/n
            W.beam(t,(x,a,zf(a)+.012),(x,b,zf(b)+.012),.034,.052,'roof2_20')
    for s,y in ((-1,start),(1,end)):
        for j in range(1,len(levels)):
            v,x,m=levels[j-1];v1,x1,_=levels[j]
            pts=[(left+x,y,zf(y)+v),(right-x,y,zf(y)+v),(right-x1,y,zf(y)+v1),(left+x1,y,zf(y)+v1)]
            W.quad(g,pts if s<0 else pts[::-1],m)
        for i in range(1,n):
            x=left+i*(right-left)/n
            W.box(t,x,y,zf(y)-thick,.016,.024,thick,'joint20')
        W.box(t,(left+right)/2,y+s*.042,zf(y)-.271,right-left+.086,.086,.311,'sky20')
    for i,(x,y,w,d) in enumerate(up):
        nx=round(w/1.2);ny=round(d/2.26)
        for j in range(ny):
            a=y-d/2+j*d/ny;b=a+d/ny
            for k in range(nx):
                p=x-w/2+k*w/nx;pn=p+w/nx
                W.quad(q,[(p,a,zf(a)+.175),(pn,a,zf(a)+.175),(pn,b,zf(b)+.175),(p,b,zf(b)+.175)],'sky20' if (j+k)%4 else 'canopy2_20')
                if k==0 or k==nx-1:
                    l=p if k==0 else pn
                    W.beam(q,(l,a,zf(a)+.088),(l,b,zf(b)+.088),.124,.263,'metal20')
                if k:W.beam(q,(p,a,zf(a)+.175),(p,b,zf(b)+.175),.054,.063,'flashing20')
            for f0 in ((a,b)if j==ny-1 else (a,)):
                W.box(q,x,f0,zf(f0)-.028 if f0 in (y-d/2,y+d/2)else zf(f0)+.163,w,.071,.254 if f0 in (y-d/2,y+d/2)else .058,'metal20')
    piece(u,g,'三跨屋盖',label+' · 金属折板挑檐与深色嵌带',0,SHELL,'剖面、拱高和背面收边估算')
    piece(u,t,'三跨屋盖',label+' · 压型板肋与竖缝',0,SHELL,'面板模数与板缝宽度示意')
    piece(u,q,'三跨屋盖',label+' · 亮色采光带',.008,'I01','亮部按条形顶窗处理，玻璃材质和分格待核')
def screens(u,f,y0,y1,fn,count,base,depth,title,thick,hh,edge=.479,pillar=.497):
    b=Mesh();g=Mesh();q=Mesh()
    def pos(y):return fn(y)-thick-edge-hh
    def section(y,x,v,top,bot):return (f.pt(y,x,bot),f.pt(y,v,bot),f.pt(y,v,top),f.pt(y,x,top))
    def block(g,a,b,d1,d2,lo,hi,m):
        prismrail(g,section(a,d1,d2,hi(a),lo(a)),section(b,d1,d2,hi(b),lo(b)),m)
    def top(y):return fn(y)-thick+.032
    def sill(y):return pos(y)+hh
    for i in range(count):
        x1=y0+i*(y1-y0)/count;x2=y0+(i+1)*(y1-y0)/count
        x=x1+pillar/2;y=x2-pillar/2
        block(b,x1,x2,0,depth,lambda _:base,pos,'wallHigh20')
        block(b,x1,x2,0,depth,sill,top,'wallHigh20')
        for a,c in ((x1,x),(y,x2)):block(b,a,c,0,depth,pos,sill,'wallHigh20')
        block(b,x,y,.167,depth,pos,sill,'slot20')
        num=round(hh/.14)
        for j in range(num):
            h=(j+.54)*hh/num
            f.beam(g,(x,.069,pos(x)+h),(y,.069,pos(y)+h),.097,.088,'vent20' if j%4 else 'vent2_20')
        for j in range(5):
            mid=x+(y-x)*j/4
            f.box(q,mid,.027,pos(mid),.055,.137,hh,'metal20' if j in (0,4) else 'vent2_20')
        for k in (0,hh):
            f.beam(q,(x-.034,-.017,pos(x)+k),(y+.034,-.017,pos(y)+k),.123,.052,'edge20')
    piece(u,b,'高窗与百叶',title+' · 随弧变高的白墙带',0,SHELL,GAP)
    piece(u,g,'高窗与百叶',title+' · 水平叶片',0,SHELL,'数量和叶片间隙估算')
    piece(u,q,'高窗与百叶',title+' · 分档竖梃与包框',0,SHELL,'分档宽按透视关系估计')
def upper(u):
    roof(u,'南馆',-80.461,-17.731,102.285,146.385,zs,2.851,[(124.006,-47.736,7.881,31.775)],37)
    roof(u,'中馆',-30.602,44.758,113.297,147.425,zm,2.684,[(129.914,-9.374,7.764,11.691),(129.914,17.369,7.764,11.786)],30)
    roof(u,'北馆',37.924,112.577,102.16,146.556,zn,2.811,[],37)
    screens(u,S,LOW,CUT,zs,8,14.681,12.206,'南馆东',2.851,1.606,.561,.56)
    screens(u,N,CUT,39.178,zm,8,17.981,9.418,'中馆东',2.684,1.802,.515,.651)
    screens(u,N,39.178,END,zn,10,14.418,10.461,'北馆东',2.811,1.802,.219,.66)
    # 西面只见部分航拍轮廓，侧高窗与东侧使用相近节奏，单列不确定性。
    for label,x,y,y1,depth,z,thick,fn in (
        ('南馆',104.105,LOW,CUT,143.68-104.105-12.206,14.681,2.851,zs),
        ('中馆',115.477,CUT,39.178,141.867-115.477-9.418,17.981,2.684,zm),
        ('北馆',104.15,39.178,END,141.867-104.15-10.461,14.418,2.811,zn)):
        g=Mesh();t=Mesh()
        def cap0(a):
            return (W.pt(x,a,z-.08),W.pt(x,a,fn(a)-thick+.017),
                    W.pt(x+depth,a,fn(a)-thick+.017),W.pt(x+depth,a,z-.08))
        for i in range(18):
            a=y+(y1-y)*i/18;b=y+(y1-y)*(i+1)/18
            prismrail(g,cap0(a),cap0(b),'wallHigh20')
            for k in range(7):
                v=k*.185
                W.beam(t,(x-.047,a+.192,fn(a)-thick-.568-v),(x-.047,b-.192,fn(b)-thick-.568-v),.111,.159,'vent20')
        piece(u,g,'西面与山墙',label+' · 西半跨顶墙',0,'I01 N08_14','西半跨顶面按航拍轮廓估算')
        piece(u,t,'西面与山墙',label+' · 西面高窗示意',0,'I01 N08_14','缺西侧正面，窗带为类推')
def west(u):
    # 背向乐群大道。沿用进深与西侧门厅位置，北端用 N08 侧照控制柱列。
    g=Mesh();p=Mesh();t=Mesh()
    for a,b,x,h,y in ((LOW,CUT,104.105,14.681,134.71),(CUT,39.178,115.477,17.981,132.23),(39.178,END,104.15,14.418,134.29)):
        W.box(g,(x+y)/2,(a+b)/2,-.27,y-x,b-a,h+.27,'wall20')
        if a==CUT:continue
        f=Frame(x,(a+b)*.5,Z,-90)
        width=b-a-7.562
        for z in (1.193,5.574):
            framed(p,f,0,width,z,2.047,round(width/2),-.083,2,'glassGY20','aluminium20',.08,False)
            f.box(p,0,-.138,z+2.047,width+.337,.37,.149,'sill20')
        for z in (10.483,11.856,13.223):f.box(p,0,-.175,z,width+.981,.362,.236,'edge20')
        for x in (-1,1):
            f.box(p,x*(width/2+1.287),-.278,0,.877,.571,h-.132,'wallHigh20')
    for s,x1,x2,y in ((-1,104.105,143.68,LOW),(1,104.15,141.867,END)):
        f=Frame((x1+x2)/2,y,Z,0 if s<0 else 180)
        wid=x2-x1
        for x in (-.361,-.12,.12,.361):
            for z in (1.083,5.411,9.64):
                framed(t,f,x*wid,wid*.224,z,3.165,5,-.132,2,'glassGY20','steel20',.104,False)
        for j in range(-2,3):
            x=j*.24*wid
            f.box(t,x,-.617,.065,1.137,1.307,15.313,'wallHigh20')
            f.box(t,x,-1.31,.065,.44,.094,13.741,'edge20')
        f.box(t,0,-1.045,13.998,wid-.096,2.23,.573,'concrete20')
        for k in (-1,1):
            fr=f.sub(k*.12*wid,-.371)
            framed(t,fr,0,5.027,.439,3.671,6,.059,1,'glassGY4_20')
            fr.box(t,0,-1.112,4.174,6.517,2.7,.208,'steel20','edgeglass20')
            for j in range(3):fr.box(t,0,-.383-j*.357,.095,5.381+2*.417*j,2.066+.692*j,.344-.111*j,'gymstone20','tread20')
        if s>0:
            f.box(g,0,-2.342,.029,wid+.395,4.718,.163,'step15')
    f=Frame(98.736,8.297,Z,-90)
    f.box(g,0,8.958,-.231,52.601,17.592,10.663,'wall20')
    for z in (1.103,5.481):framed(p,f,0,52.43,z,4.11,31,0,2,'glassGY20','steel20',.089)
    f.box(g,0,8.334,10.086,53.501,18.412,.657,'edge20','soffit20')
    for s in (-1,1):
        fr=f.sub(s*26.34,8.772,0,s*90)
        for z in (1.12,5.478):framed(p,fr,0,16.472,z,4.282,10,-.076,2)
    f.box(t,0,-2.116,5.076,17.842,4.657,.419,'metal20','edgeglass20')
    for k in (-1,1):
        f.cyl(t,k*7.517,-3.614,.09,.232,5.01,'sill20',14)
        framed(t,f,3.073*k,5.67,.814,3.604,6,-.269,1,'glassGY4_20')
    for j in range(5):f.box(t,0,-.33-j*.418,.091,17.11+.719*j,.901+.795*j,.719-.142*j,'gymstone20','tread20')
    f.box(g,0,-3.85,.038,26.73,8.615,.148,'step15')
    piece(u,g,'西面与山墙','分馆墙体与西门厅体量',0,'I01 N08_14 P21_20','西侧与山墙进深沿用 v19 轮廓，未推出室内平面')
    piece(u,p,'西面与山墙','门厅框扇与侧面窗带',.008,'I01 P22_24','正面资料有限，分格和朝向为估算')
    piece(u,t,'西面与山墙','北端扶壁、南端入口和西侧挑檐',.011,'N08_14 I01','仅北面见部分墙柱，其余方向借用旧模型窗、门节奏')
def barred(g,f,x,z,w,h,n=8):
    framed(g,f,x,w,z,h,2,.165,2,'glassGY4_20','metal20',.042)
    for j in range(n+1):
        f.box(g,x+w*(j/n-.5),.025,z,.024,.028,h,'gympost20')
    for j in (.07,.68,.936):f.box(g,x,.018,z+j*h,w,.031,.033,'metal20')
def bins(g,f,x,y,z=.218):
    f.box(g,x,y,z,1.221,.584,.077,'darkMesh20')
    f.box(g,x,y,z+.074,1.225,.618,.688,'metal20')
    for s in (-1,1):
        f.box(g,x+s*.289,y-.313,z+.091,.488,.018,.626,'joint20' if s<0 else 'amber20')
        f.box(g,x+s*.289,y-.334,z+.654,.409,.051,.109,'dark20')
    for q in (-.608,0,.608):f.box(g,x+q,y,z+.658,.051,.53,.266,'steel20')
    f.box(g,x,y,z+.889,1.352,.72,.056,'edge20')
def pole(g,f,x,y,z=.184,h=5.338):
    f.cyl(g,x,y,z,.079,.242,'metal20',10,.068)
    f.cyl(g,x,y,z+.2,.059,h-.248,'steel20',10,.034)
    for a,b in zip((0,.395,.718),(.395,.718,.973)):
        def pt(a):return (x,y+a,h+z-.031+.166*a-.088*a*a)
        pipe(g,f,pt(a),pt(b),'steel20',.032)
    f.box(g,x,y+.875,h+z-.031,.163,.56,.09,'joint20','metal20')
    f.box(g,x,y+.919,h+z-.071,.162,.498,.044,'orb20')
