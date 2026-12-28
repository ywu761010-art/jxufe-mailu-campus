"""v12 公寓外景零部件。局部 X 向观察者右，Y 由室外朝内，Z 以室外地坪为零，单位 m。"""
from modules import *
import study10 as stage
A=Frame(0,0)
def colors():
    palette.update({
      'tileW12':'e4e1da','jamb12':'eff0eb','pale12':'d1d0ca','chalk12':'e7e9e8',
      'slip12':'9c9b96','shadow12':'524f4d','shale12':'666367','ink12':'313e47',
      'brown12':'82766e','slab12':'eae7e1','grey12':'aea9a1','dry12':'b2aea3',
      'fins12':'e0dacb','strip12':'988f82','brass12':'a29883','iron12':'435664',
      'steel12':'b2b9b7','glassBlue12':'47677b','glassSlate12':'37505e','glassPC12':'304355',
      'glassA12':'657f8b','glassPane12':'7899a5','glassWhite12':'95adb2','glassDoor12':'264454',
      'brickJ12':'b69794','brickX12':'a19e9a','brickN12':'918d88','china12':'d8d8d3',
      'heBlue12':'4aaad6','azureJ12':'59b3dc','az12':'5fb6d9','tealJ12':'48a8ca',
      'capX12':'80c6df','railN12':'66615b','railB12':'4f8da5','railH12':'5a544d',
      'north12':'d5d4d1','northW12':'e5e4dc','stoneN12':'85776b','darkN12':'68686a',
      'bronzeN12':'81776d','tileN12':'606164','coolN12':'898789','charN12':'3d4449',
      'new12':'e9e7e4','nSide12':'8c8888','soffit12':'b1ada8','dark12':'404449',
      'loft12':'7c7878','louN12':'44484d','terr12':'b16147','terrShade12':'914532',
      'ridge12':'cc7959','brk12':'c9c0ad','resStone12':'a29a90','stair12':'d9d5ce',
      'warmLit12':'fff4d2','leafGlass12':'879b99','glaze12':'a3aaa8','rustN12':'94766a'})
def shaders():
    for k,m in materials.items():
        if type(k)!=str or not k.endswith('12') or not m.node_tree:continue
        b=m.node_tree.nodes.get('Principled BSDF')
        if k.startswith('glass') or k=='leafGlass12':
            b.inputs['Emission Color'].default_value=b.inputs['Base Color'].default_value
            b.inputs['Emission Strength'].default_value=.16
            b.inputs['Roughness'].default_value=.216
        elif k in ('iron12','steel12','railN12','railB12','railH12','louN12','charN12'):
            b.inputs['Metallic'].default_value=.368
            b.inputs['Roughness'].default_value=.39
        elif k=='warmLit12':
            b.inputs['Emission Color'].default_value=b.inputs['Base Color'].default_value
            b.inputs['Emission Strength'].default_value=1.45
def system(u,idx=0):
    b=u.blocks[idx];x,y,w,d,ang=b.ab
    return Frame(x,y,u.base+b.z,ang),w,d,b.h,b.n
def side(f,d,j):
    return f.sub(0,j*d*.5,0,0 if j<0 else 180)
def end(f,w,j):
    return f.sub(j*w*.5,0,0,90 if j>0 else -90)
def record(u,g,layer,name,bev=0,**kw):
    assert len(g.v)>0,(u.key,name)
    return stage.piece(u,g,layer,name,bev,**kw)
lib={}
def put(u,f,layer,title,token,source,scale=(1,1,1)):
    """同拓扑的开间按本栋开间宽度缩放 X，层高、尺寸不相同的结构分库存储。"""
    if token not in lib:
        g=Mesh()
        source(g)
        lib[token]=buildmesh('住区12 │ '+' '.join(map(str,token)),g.v,g.f,g.mi,list(g.keys),g.sm)
    mesh=lib[token]
    col,p=stage.collection(u,layer)
    o=locate(bpy.data.objects.new(u.key+' │ '+title,mesh),col,(f.x,f.y,f.z),p)
    o.rotation_euler[2]=radians(f.a)
    o.scale=scale
    i=stage.items[u.key]
    for k,v in [('编号',u.key),('阶段','v'+str(i['ver'])),('参考',i['src']),('分层',layer),('部位',title),('估算',i['est']),
                ('形制依据',i['obs']),('共享单元',mesh.name)]:o[k]=v
    stage.parts[u.key].append((o.name,layer,i['src'],i['est'],len(mesh.vertices),len(mesh.polygons)))
    return o
def base_slab(u,f,w,d,g,top=.235):
    floor=min(-.32,min(height(*f.xy(i*w*.5,j*d*.5))-f.z for i in (-1,1) for j in (-1,1))-.2)
    f.box(g,0,0,floor,w+.06,d+.06,top-floor-.049,'slip12')
    f.box(g,0,0,top-.055,w+.17,d+.17,.055,'stair12')
def ledge(g,f,x,y,z,w,l,h,material='slab12',cap='pale12'):
    f.box(g,x,y,z,w,l,h-.056,material)
    f.box(g,x,y,z+h-.056,w+.044,l+.042,.056,cap)
def roof(g,f,w,d,z,par=.62,col='slab12',cw=.19):
    # 顶面的轻坡找平、泛水与窄压顶，天沟在女儿墙内侧。
    f.box(g,0,0,z-.227,w+.045,d+.045,.23,col)
    f.box(g,0,0,z+.002,w-.22,d-.22,.074,'loft12')
    for s in [-1,1]:
        for p,l in [(side(f,d,s),w),(end(f,w,s),d-2*cw)]:
            p.box(g,0,cw*.5,z,l,cw,par,col)
            p.box(g,0,cw*.5,z+par,l+.012,cw+.075,.053,'slip12')
            p.box(g,0,cw+.13,z+.068,l-.42,.27,.033,'shale12')
def window(g,f,x,y,z,w,h,n=2,m='glassBlue12',frame='jamb12',trans=.72,s=.051,sill=True,band=True):
    """窗外边以 y 为面，向街方向出小披水，框、扇、气窗分开。"""
    if band:f.box(g,x,y-.021,z-.042,w+.093,.063,h+.091,'shadow12')
    f.box(g,x,y-.051,z,w,.041,h,m)
    for i in range(n+1):
        f.box(g,x-w/2+i*w/n,y-.09,z,s if i in (0,n)else s*.8,.077,h,frame)
    for dz in ((0,h) if trans is None else (0,h*trans,h)):
        f.box(g,x,y-.092,z+dz-.5*s,w+s,.081,s,frame)
    if sill:f.box(g,x,y-.131,z-.105,w+.21,.285,.093,'pale12')
def entrance(g,f,x,y,z,w,h,divs=4,frame='steel12'):
    window(g,f,x,y,z,w,h,divs,'glassDoor12',frame,.773,s=.076,sill=False)
    for s in (-1,1):
        f.box(g,x+s*.127,y-.2,z+.779,.034,.037,.53,'steel12')
        for t in (.843,1.255):f.box(g,x+s*.127,y-.154,z+t,.035,.115,.032,'steel12')
    f.box(g,x,y-.13,z+1.02,w-.054,.015,.049,'glaze12')
    f.box(g,x,y-.192,z-.038,w+.27,.41,.074,'grey12')
def steps(g,f,x,y,z,w,count=2,run=.338,ground=.09):
    for i in range(count):
        height0=(z-ground)*(i+1)/count
        f.box(g,x,y-(count-i-.5)*run,ground-.16,w,run+.009,.16+height0,'stair12')
        f.box(g,x,y-(count-i)*run+.032,ground+height0-.013,w-.145,.043,.012,'slip12')
def battens(g,f,x,y,z,w,h,count,material='strip12',special=False):
    f.box(g,x,y,z,w,.11,h,'shadow12')
    for s in (-1,1):
        f.box(g,x+s*w*.5,y-.082,z,.052,.145,h,'fins12')
        f.box(g,x,y-.082,z+(.5+s*.5)*h,w+.053,.145,.049,'fins12')
    if special:f.box(g,x,y-.105,z,.044,.121,h+.012,'fins12')
    for i in range(count):
        f.box(g,x,y-.070,z+(i+.5)*h/count,w-.044,.094,.665*h/count,material)
def rails(g,f,x,y,z,w,h=.995,col='railH12',n=3,post=3):
    for i in range(n):
        f.box(g,x,y,z+h*(i+1)/n-.022,w,.055,.047 if i<n-1 else .076,col)
    for i in range(post):
        f.box(g,x-w/2+(i+.5)*w/post,y,z,.043,.051,h,col)
def drain(g,f,x,y,dz,top,col='pale12',r=.051):
    f.cyl(g,x,y,dz,r,top-dz,col,8)
    for j in range(max(1,int((top-dz)/3))):
        f.box(g,x,y+.027,dz+1.47+j*3.02,r*2.42,r*2.99,.079,'slip12')
    f.cyl(g,x,y,top-.24,r*1.65,.235,col,8,r*2.42)
def grating(g,f,x,y,z,w,d,high=2.35,c='iron12',spacing=.86):
    # 屋顶端架，z 从屋面起，周圈深梁、立柱、多道薄格栅。
    for j in (-1,1):
        for k in range(4):
            u=x+(w-1.8)*(k/3-.5)
            f.box(g,u,y+j*(d/2-.94),z,.154,.15,high,'iron12')
        f.box(g,x+j*(w/2-.09),y,z+high-.186,.18,d,.195,c)
        f.box(g,x,y+j*(d/2-.082),z+high-.148,w,.164,.166,c)
        for q in [1.1,2.08]:
            f.box(g,x,y+j*(d/2-.36),z+high-q*.45,w-.41,.052,.053,c)
    for count,xdir in ((round(w/spacing),True),(round(d/spacing),False)):
        for k in range(1,count):
            t=k/count-.5
            f.box(g,x+(w*t if xdir else 0),y+(0 if xdir else d*t),z+high-(.11 if xdir else .17),
                  .082 if xdir else w,d if xdir else .076,.13 if xdir else .062,c)
def fan(g,f,x,y,z,w=.845):
    # 外机及悬挑架简化。仅按可见类型估排，避免纹理贴面。
    for s in (-1,1):
        f.box(g,x+s*w*.333,y-.15,z-.081,.061,.473,.064,'steel12')
    f.box(g,x,y-.165,z,w,.308,.55,'china12')
    f.cyl(g,x+w*.39,y-.117,z+.035,.032,.434,'slip12',6)
    f.rod(g,(x-.09,y-.315,z+.28),(x-.09,y-.35,z+.28),.218,'ink12',12)
    f.rod(g,(x-.09,y-.353,z+.28),(x-.09,y-.374,z+.28),.05,'steel12',8)
    for j in (-1,0,1):
        f.box(g,x-.09,y-.365,z+.28+j*.103,.389,.017,.012,'steel12')
    f.box(g,x+.256,y-.326,z+.073,.093,.013,.398,'slip12')
def lines(g,f,x,y,z,w,d,rows=5,col='grey12'):
    for i in range(1,rows):f.box(g,x,y,z+d*i/rows,w,.011,.013,col)
def label(u,f,txt,x,y,z,w,h):
    c,p=stage.collection(u,'05 入口与雨篷')
    glyph(u.key+' │ '+txt,txt,f.pt(x,y,z),w,h,.018,'chalk12',c,p,yaw=f.a)
