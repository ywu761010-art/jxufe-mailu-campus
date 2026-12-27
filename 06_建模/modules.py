"""重复构件。字形转成网格，不带外链字体；立面局部坐标为横向 u、向内 v、向上 z。"""
from kit import *
facesigs={};fontcache={};lettercache={}
def glyph(label,txt,center,width,h,thick,col,group_obj,parent=None,yaw=0,flat=False,font='simhei.ttf',spacing=1.1):
    k=(txt,font,spacing,col)
    if k not in lettercache:
        if font not in fontcache:
            fp=Path(os.environ.get('WINDIR',r'C:\Windows'))/'Fonts'/font
            if not fp.exists():fp=fp.parent/'simhei.ttf'
            fontcache[font]=bpy.data.fonts.load(str(fp))
        curve=bpy.data.curves.new('临时字形',type='FONT')
        curve.body=txt;curve.font=fontcache[font];curve.size=1;curve.space_character=spacing
        curve.extrude=.06;curve.align_x='CENTER';curve.align_y='CENTER';curve.resolution_u=4
        ob=bpy.data.objects.new('转网格',curve);group_obj.objects.link(ob)
        deps=bpy.context.evaluated_depsgraph_get()
        ev=ob.evaluated_get(deps)
        m=bpy.data.meshes.new_from_object(ev,depsgraph=deps)
        bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(curve)
        m.name='字模 · '+txt[:14]
        lo=Vector([min(v.co[j] for v in m.vertices) for j in range(3)])
        hi=Vector([max(v.co[j] for v in m.vertices) for j in range(3)])
        mid=(lo+hi)*.5
        for v in m.vertices:
            v.co-=mid
            for j in range(3):v.co[j]/=max(hi[j]-lo[j],.0001)
        m.update();m.materials.append(mat(col));lettercache[k]=m
    o=locate(bpy.data.objects.new(label,lettercache[k]),group_obj,center,parent)
    o.rotation_euler=(0 if flat else pi/2,0,radians(yaw))
    o.scale=(width,h,thick);o['文字']=txt
    return o
def releasefonts():
    for f in fontcache.values():
        bpy.data.fonts.remove(f,do_unlink=True)
def glazing(g,fr,x,y,z,w,h,m='glass',nx=2,ny=1,frame='metal',s=.075,ledge=False):
    fr.box(g,x,y,z,w,.092,h,m)
    for i in range(nx+1):
        fr.box(g,x-w/2+i*w/nx,y-.058,z,s,.105,h,frame)
    for j in range(ny+1):
        fr.box(g,x,y-.058,z+h*j/ny-s/2,w+s,.108,s,frame)
    if ledge:fr.box(g,x,y-.065,z-.118,w+.24,.34,.12,'stone2')
def panelgrid(g,fr,x,y,z,w,h,nx,ny,style='normal',seed=0,frame='metal',s=.09):
    """立面分格，面板与框架分别有真实厚度。"""
    choices=['glass','glass','glass2','glass3','glass5'] if style=='normal' else ['glass3','glass','glass3','glass4','azure'] if style=='sky' else ['glass2','glass5','glass2','glass','glass5']
    for j in range(ny):
        for i in range(nx):
            colour=choices[(13*i+3*j+int(seed)+i*j)%len(choices)]
            fr.box(g,x+w*((i+.5)/nx-.5),y,z+j*h/ny,w/nx,.105,h/ny,colour)
    for i in range(nx+1):fr.box(g,x-w*.5+i*w/nx,y-.07,z,s,.12,h,frame)
    for j in range(ny+1):fr.box(g,x,y-.073,z+h*j/ny-s*.5,w+.12,.125,s,frame)
def stair(g,fr,w,d,z,h,n,m='stair',x=0,y=0,band=True):
    # 面向街道的楼梯，由近向远上行
    for i in range(n):
        fr.box(g,x,y+d*(i+.5)/n,z-.07,w,d/n+.008,h*(i+1)/n+.07,m,top=m)
        if band:fr.box(g,x,y+d*i/n-.021,z+h*(i+1)/n-.052,w+.03,.1,.055,'stone')
def railing(g,fr,x,y,z,w,h=1,m='steel',step=1.8,rows=3,r=.045):
    for i in range(rows):
        fr.box(g,x,y,z+h*(i+1)/rows-r*.5,w,r*1.8,r*1.25 if i==rows-1 else r,m)
    n=max(1,round(w/step))
    for i in range(n+1):fr.box(g,x-w/2+i*w/n,y,z,r*1.45,r*1.5,h,m)
def wallframe(g,fr,x,y,z,w,h,b,d,m,base=False):
    for a in [-1,1]:fr.box(g,x+a*(w-b)*.5,y,z,b,d,h,m)
    fr.box(g,x,y,z+h-b,w,d,b,m)
    if base:fr.box(g,x,y,z,w,d,b,m)
def front(x,y,w,d,a,z=0):
    f=Frame(x,y,z,a)
    return [(f.sub(0,-d/2),w),(f.sub(w/2,0,0,90),d),(f.sub(0,d/2,0,180),w),(f.sub(-w/2,0,0,270),d)]
def asset(u,title,g,bev=0):
    if not g.v:return
    c,p=unitgroup(u);return g.finish(u.key+' │ '+title,c,p,bev)
def roofedge(g,fr,w,d,z,m='wall',h=.55,r=.22):
    for s in (-1,1):
        fr.box(g,0,s*(d-r)/2,z,w,r,h,m)
        fr.box(g,s*(w-r)/2,0,z,r,d,h,m)
        fr.box(g,0,s*(d-r)/2,z+h,w+.1,r+.12,.09,'silver')
        fr.box(g,s*(w-r)/2,0,z+h,r+.12,d+.1,.09,'silver')
def hvac(g,fr,w,d,h,n=3):
    for i in range(n):
        x=(i-(n-1)/2)*2.15
        fr.box(g,x,0,h,1.66,1.5,1.05,'silver')
        fr.box(g,x,-.75,h+.16,1.34,.09,.64,'steel')
        fr.cyl(g,x,0,h+1.05,.56,.065,'joint',12)
        fr.cyl(g,x,0,h+1.11,.20,.065,'silver',10)
    fr.box(g,0,1.2,h+.15,n*2.3,.55,.46,'metal')
def awning(g,fr,x,y,z,w,d,m='metal',hc=.27,pitch=1.8):
    fr.box(g,x,y,z,w,d,hc,'glass3')
    nt=int(w/pitch)+1
    for i in range(nt+1):
        fr.box(g,x-w/2+w*i/nt,y,z-.035,.12,d+.23,hc+.065,m)
    for j in [-.5,0,.5]:fr.box(g,x,y+d*j,z-.1,w+.3,.15,hc+.1,m)
def roofhip(g,fr,w,d,z,h,m='tile',shorten=.25):
    a,b=w/2+.4,d/2+.4
    u=max(.15,a-b*shorten);v=min(.14,b*.5)
    p=[(-a,-b,z),(a,-b,z),(a,b,z),(-a,b,z)]
    q=[(-u,-v,z+h),(u,-v,z+h),(u,v,z+h),(-u,v,z+h)]
    for i in range(4):fr.quad(g,[p[i-1],p[i],q[i],q[i-1]],m)
    fr.box(g,0,0,z+h-.05,2*u+.19,.49,.18,m)
    for i in [-1,1]:fr.box(g,0,b*i,z-.12,w+1,.15,.19,m)
def arch(g,fr,x,y,z,w,hh,thick,dep,m):
    # 竖直弧拱，沿局部 X 轴排布
    r=w/2
    for a in [-1,1]:fr.box(g,x+a*(r-thick/2),y,z,thick,dep,hh-r,m)
    def p(a,rr):return (x+rr*cos(a),y,z+hh-r+rr*sin(a))
    for i in range(16):fr.beam(g,p(i*pi/16,r-thick/2),p((i+1)*pi/16,r-thick/2),dep,thick,m)
def modular_windows(g,f,length,dep,h,n,level=0,grid=3.7,style='campus',skip=0,sill=.95,mins=1):
    bays=max(mins,int(round((length-.92)/grid)))
    pitch=(length-.98)/bays
    for i in range(bays):
        x=(i+.5-bays/2)*pitch
        for j in range(skip,n):
            bottom=level+j*h/n;ht=h/n
            mode=(i*11+j*7+int(abs(length)))%7
            pane=['glass','glass5','glass3','glass2','glass','glass2','glass3'][mode]
            if style=='utility':
                f.box(g,x,-.051,bottom+ht*.44,min(pitch*.5,1.65),.13,ht*.28,pane)
                continue
            elif style=='ribbon':
                glazing(g,f,x,-.04,bottom+ht*.28,pitch*.92,ht*.49,pane,2,1,'metal',.085)
            else:
                wh=ht*.49;ww=pitch*(.64 if style!='office' else .79)
                glazing(g,f,x,-.048,bottom+sill,ww,wh,pane,2+(i%3==1),1,'silver',.068,style=='campus')
def porch(g,fr,w,z=0,glass='glass',depth=3.2,h=4,stone='stone'):
    panelgrid(g,fr,0,-.13,z+.15,w,h-.15,max(3,int(w/1.35)),2,'dark',1,'silver')
    fr.box(g,0,-depth*.5,z+h,w+1,depth+.45,.34,stone)
    fr.box(g,0,-depth-.15,z+h+.12,w+.95,.14,.22,'metal')
    for side in [-1,1]:
        fr.box(g,side*(w/2-.25),-depth+.31,z,.48,.48,h,stone)
        fr.box(g,side*.22,-.34,z+.9,.062,.12,.86,'metal')
    stair(g,fr,w+1,1.24,z,.36,3,x=0,y=-depth-1)

