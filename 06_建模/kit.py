"""Blender 4.5 造型和材质库。无扩展、无在线依赖，场景内无自执行脚本。"""
import bpy,os,sys,random,time,math,colorsys
from mathutils import Vector,Quaternion,Matrix
from mathutils.geometry import tessellate_polygon
from plan import *
from math import tau
# 外部入口只在独立空场景中使用
STAGE=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 1
WHITE=STAGE==1
SAMPLE=STAGE==2
FINAL=STAGE>=3
rng=random.Random(2688)
palette={
'clay':'fffef8','paper':'ebeeed','claybase':'a4b2ac','claypath':'ddd9cf','clayroad':'667477','claypool':'4d899a','clayfield':'839d91','claytrack':'a8796e','clayedge':'a5b3b3','clayplaza':'dfcaac',
'ivory':'eeeae0','porcelain':'fffaf0','white':'f6f7f8','stone':'bbb9af','stone2':'c7c3b9','warm':'d5c7af','granite':'a8a4a1','limestone':'e7dcc9','sand':'d0b18c','wall':'d2d1c9','panel':'dcdcd5','joint':'89837b','dark':'283537','roof':'969996','roofDark':'52585b','metalBlue':'5792ad','seam':'80afc6','tile':'ac604a','slate':'54565b','stripe':'343a40','silver':'bac5c1','metal':'d5d7d6','steel':'506063','bronze':'8d765b','gold':'cbae63','glass':'406576','glass2':'324951','glass3':'638596','glass4':'84aab3','glass5':'264052','frost':'b6c6c8','azure':'346e99','aqua':'66b7d3','lakeblue':'0075a0','red':'b6221d','verm':'cc3723','flag':'c12525','brick':'a25039','coral':'ba644f','rust':'a35635','asphalt':'616668','roadedge':'999e9d','walk':'c5bfb2','line':'ede9db','yellow':'e2b950','pave':'d9c9ad','pavePink':'c6a79b','marble':'c9c6c2','brown':'72605a','terracotta':'cc9666','charcoal':'716e69','cream':'e7dabc','braid':'a36652','stair':'d9d3c7','water':'337f81','pool':'539ea8','poolEdge':'78b5bf','foam':'bbd4cb','turf':'79934c','lawn':'8c9f52','grass':'8d9f57','meadow':'9caa67','dirt':'918663','earth':'807354','mulch':'6b4c39','wood':'7c5536','bark':'564836','leaf':'507738','hedge':'41642a','bush':'65902f','lime':'84a94a','wine':'6d3533','copper':'934635','goldleaf':'aba738','parkland':'647f49','courtBlue':'497e88','courtGreen':'538b7c','clayred':'bc6047','running':'b45542','tennis':'638691','pitch':'557e48','pitch2':'629055','pitch3':'56834c','orange':'c76032','night':'172929','ink':'243839','chill':'889895','distant':'d2d1be','board':'2b6265','greyBlue':'8fadb7','led':'e1cf96','sandstone':'dfb285','blueRail':'3d8da9','rubber':'32423b','green':'4e894e','concrete':'b3b2ab','brickred':'913c36','wire':'687c7c','wiregreen':'367668','seating':'7e98a1','transparent':'6bafbe','pink':'efb9a8'}
if STAGE>=4:palette.update({'water':'68723a','washstone':'8b755f','bedrock':'655748','pebble':'9d9480','goldleaf':'b29b44'})
if STAGE>=5:palette.update({'water':'587353','sand':'d8bb8d','jingpink':'d9ac9f','heAqua':'67b8db','hepearl':'b8b6ad','towerGrey':'786e61'})
def rgbhex(s):
    def v(i):
        t=int(s[i:i+2],16)/255;return t/12.92 if t<.04045 else ((t+.055)/1.055)**2.4
    return (v(0),v(2),v(4),1.)
materials={};groups={};parents={};cache={};records=[];lights=[];cameras={}
def mat(k):
    if type(k)!=str:return k
    if k in materials:return materials[k]
    if STAGE>=9 and k not in palette and (len(k)!=6 or any(c not in '0123456789abcdefABCDEF' for c in k)):
        raise KeyError('装配时未注册材质 '+k)
    col=rgbhex(palette.get(k,k if len(k)==6 else 'ff00ff'))
    m=bpy.data.materials.new(k+' · '+palette.get(k,k))
    m.diffuse_color=col;m.use_nodes=True
    tree=m.node_tree;n=tree.nodes;L=tree.links.new
    b=n.get('Principled BSDF')
    b.inputs['Base Color'].default_value=col
    b.inputs['Roughness'].default_value=.76
    b.inputs['Specular IOR Level'].default_value=.27
    if k.startswith('glass') or k in ['azure','lakeblue','frost','aqua','transparent']:
        b.inputs['Roughness'].default_value=.21
        b.inputs['Metallic'].default_value=.26
        b.inputs['Specular IOR Level'].default_value=.46
        if k=='transparent':
            b.inputs['Transmission Weight'].default_value=.37
            # 只给护栏用的低反射清玻。混入直穿光避免两面玻璃的叠色。
            tr=n.new('ShaderNodeBsdfTransparent'); tr.location=(0,-365)
            mx=n.new('ShaderNodeMixShader');mx.location=(310,40);mx.inputs[0].default_value=.79
            L(b.outputs[0],mx.inputs[1]);L(tr.outputs[0],mx.inputs[2]);L(mx.outputs[0],n.get('Material Output').inputs[0])
            m.diffuse_color=col[:3]+(.26,)
    if k in ['water','pool','foam']:
        b.inputs['Roughness'].default_value=.145 if k!='foam' else .35
        b.inputs['Metallic'].default_value=.10
        b.inputs['Specular IOR Level'].default_value=.52
        b.inputs['IOR'].default_value=1.36
    if k in ['gold','bronze','steel','silver','metal','metalBlue','seam']:
        b.inputs['Roughness'].default_value=.45;b.inputs['Metallic'].default_value=.4
    if k in ['shopCherry','shopStrip','shopGlass','shopB','shopDark','shopTrim','shopM']:
        b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=.61
    if k=='led':
        b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=.5
    sport=STAGE>=20 and k in ('field20','fieldEdge20','track20','westGrass20','grassedge20','slope20','westStone20','westSeat20','westTop20','gymstone20','ramp20','ramp2_20','rearBrick20')
    if sport or (k=='sand' and STAGE>=5) or k.startswith('叶') or k in ['turf','grass','lawn','meadow','parkland','pitch','pitch2','pitch3','asphalt','concrete','roof','granite','water','pool','bark','stone','dirt','running','hedge','leaf','bush','copper','wine','earth','marble','pave','wall','tile','brick','walk','terracotta','clayred','ivory']:
        tc=n.new('ShaderNodeTexCoord');tc.location=(-930,50)
        no=n.new('ShaderNodeTexNoise');no.location=(-745,50)
        L(tc.outputs['Object'],no.inputs['Vector'])
        veg=k.startswith('叶') or k in ['turf','grass','lawn','meadow','parkland','bush','leaf','hedge','wine']
        wash=k in ['water','pool']
        no.inputs['Scale'].default_value=2.669 if sport else 1.75 if wash else 4.85 if k.startswith('叶') or k in ['hedge','bush','wine','leaf','copper'] else .37 if veg else 2.6
        no.inputs['Detail'].default_value=4.3;no.inputs['Roughness'].default_value=.72
        ramp=n.new('ShaderNodeValToRGB');ramp.location=(-450,200)
        r=ramp.color_ramp
        s=.33 if sport else .41 if k=='sand' else .74 if k.startswith('叶') else .39 if veg else .23 if k in ['asphalt','roof','running','water','earth'] else .10 if k!='ivory' else .048
        r.elements[0].color=tuple(v*(1-s) for v in col[:3])+(1,)
        r.elements[1].color=tuple(v*(1+s) for v in col[:3])+(1,)
        r.elements[0].position=.25;r.elements[1].position=.75
        L(no.outputs['Fac'],ramp.inputs[0]);L(ramp.outputs[0],b.inputs['Base Color'])
        bump=n.new('ShaderNodeBump');bump.location=(-300,-130)
        bump.inputs['Strength'].default_value=.48 if k.startswith('叶') else .24 if wash or veg else .14
        bump.inputs['Distance'].default_value=.066 if k=='sand' else .21 if k.startswith('叶') else .076 if wash else .056 if veg else .009
        L(no.outputs['Fac'],bump.inputs['Height']);L(bump.outputs[0],b.inputs['Normal'])
        if STAGE>=4 and wash:
            import atmosphere
            atmosphere.ripples(n,L,no,bump)
    if k in ['至善黄砖','环带灰砖']:
        a,b1,c1=(('e5b465','d79b58','9a7444')if k=='至善黄砖' else ('82766d','746865','b9b3a2'))
        tc=n.new('ShaderNodeTexCoord');tc.location=(-920,-50)
        bricks=n.new('ShaderNodeTexBrick');bricks.location=(-660,-30)
        L(tc.outputs['Object'],bricks.inputs['Vector'])
        for i,k1 in enumerate((a,b1,c1)):bricks.inputs[i+1].default_value=rgbhex(k1)
        for key,value in [('Scale',1.),('Mortar Size',.0047),('Mortar Smooth',.004),('Brick Width',.265),('Row Height',.144)]:
            bricks.inputs[key].default_value=value
        L(bricks.outputs['Color'],b.inputs['Base Color'])
        bump=n.new('ShaderNodeBump');bump.location=(-333,-190)
        bump.inputs['Strength'].default_value=.21;bump.inputs['Distance'].default_value=.003
        bump.invert=True
        L(bricks.outputs['Fac'],bump.inputs['Height']);L(bump.outputs[0],b.inputs['Normal'])
    materials[k]=m;return m
def subgroup(key,label,p=None):
    if key in groups:return groups[key]
    g=bpy.data.collections.new(label)
    (p or bpy.context.scene.collection).children.link(g)
    groups[key]=g
    return g
def group(zone,cat=None,k=None):
    g=subgroup(zone,zone+'  '+zones[zone])
    if not cat:return g
    g=subgroup((zone,cat),zone+' │ '+cat,g)
    if not k:return g
    return subgroup((zone,cat,k),k+'  '+units[k].label,g)
def unitgroup(u):
    col=group(u.zone,'01 建筑',u.key)
    if u.key not in parents:
        obj=bpy.data.objects.new(u.key+' · '+u.label,None);col.objects.link(obj)
        obj.empty_display_type='PLAIN_AXES';obj.empty_display_size=2.2
        obj.location=(*u.xy,u.base);obj['编号']=u.key;obj['名称']=u.label;obj['区域']=zones[u.zone]
        obj['资料']=u.sources;obj['轮廓依据']=u.osm;obj['层数']=u.floors;obj['估算与偏差']=u.note
        obj['平面坐标(m)']=[round(v,3) for v in u.xy]
        obj['推定基高(m)']=round(u.base,3)
        parents[u.key]=obj
        obj.show_name=False
    return col,parents[u.key]
def locate(o,g,p,parent=None):
    g.objects.link(o)
    if parent:
        o.parent=parent
        o.location=Vector(p)-parent.location
    else:o.location=p
    return o
def buildmesh(name,vertices,faces,mi,materials_list,smooth=None):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],faces)
    for m in materials_list:mesh.materials.append(mat(m))
    mesh.polygons.foreach_set('material_index',mi)
    if smooth:
        for j in smooth:mesh.polygons[j].use_smooth=True
    mesh.update()
    return mesh
class Mesh:
    """单个可编辑部件。点使用米制世界坐标，写入时换为对象局部坐标。"""
    def __init__(self):
        self.v=[];self.f=[];self.mi=[];self.keys={};self.sm=[]
    def __len__(self):return len(self.f)
    def face(self,ids,m,smooth=False):
        if smooth:self.sm.append(len(self.f))
        self.f.append(tuple(ids));self.mi.append(self.keys.setdefault(m,len(self.keys)))
    def plane(self,pts,m):
        i=len(self.v);self.v.extend(pts);self.face(range(i,i+len(pts)),m)
    def quad(self,p,q,r,s,m):self.plane((p,q,r,s),m)
    def prism(self,p,z,h,m,top=None):
        if len(p)<3 or h<=.00001:return
        if area(p)<0:p=p[::-1]
        i=len(self.v);k=len(p)
        self.v.extend([(x,y,z) for x,y in p]);self.v.extend([(x,y,z+h) for x,y in p])
        self.face(range(i+k-1,i-1,-1),m)
        self.face(range(i+k,i+k+k),top or m)
        for j in range(k):
            l=i+j;t=i+(j+1)%k;self.face((l,t,t+k,l+k),m)
    def box(self,x,y,z,w,d,h,m,a=0,top=None):
        if w<=0 or d<=0 or h<=0:return
        if not a:
            l=x-w/2;r=x+w/2;t=y+d/2;b=y-d/2
            self.prism([(l,b),(r,b),(r,t),(l,t)],z,h,m,top)
        else:self.prism(rect(x,y,w,d,a),z,h,m,top)
    def cylinder(self,x,y,z,r,h,m,n=18,r2=None,a=0,top=None,smooth=True):
        if h<=0 or r<=0:return
        p=arc(x,y,r,a,a+360,n)[:-1]
        i=len(self.v)
        self.v.extend((u,v,z) for u,v in p)
        self.v.extend((u,v,z+h) for u,v in (p if r2 is None else arc(x,y,max(.001,r2),a,a+360,n)[:-1]))
        self.face(range(i+n-1,i-1,-1),m)
        self.face(range(i+n,i+2*n),top or m)
        for j in range(n):
            l=i+j;t=i+(j+1)%n;self.face((l,t,t+n,l+n),m,smooth)
    def beam(self,p,q,width,height,m):
        a=Vector(p);b=Vector(q);v=b-a
        if v.length<.00001:return
        u=v.normalized();w=u.cross(Vector((0,0,1)))
        if w.length<.0001:w=Vector((0,1,0))
        w.normalize();h=u.cross(w).normalized()
        i=len(self.v)
        self.v.extend(tuple(o+w*x*width/2+h*y*height/2) for o in (a,b) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)])
        self.face((i+3,i+2,i+1,i),m);self.face((i+4,i+5,i+6,i+7),m)
        for j in range(4):
            l=i+j;t=i+(j+1)%4;self.face((l,t,t+4,l+4),m)
    def rod(self,p,q,r,m,n=8,r2=None):
        a,b=Vector(p),Vector(q);v=b-a
        if v.length<.00001:return
        u=v.normalized();w=u.orthogonal().normalized();h=u.cross(w)
        i=len(self.v)
        pts=[w*cos(j*tau/n)+h*sin(j*tau/n) for j in range(n)]
        self.v.extend(tuple(o+s*max(.001,c)) for o,c in [(a,r),(b,r2 if r2!=None else r)] for s in pts)
        self.face(range(i+n-1,i-1,-1),m);self.face(range(i+n,i+2*n),m)
        for j in range(n):
            l=i+j;t=i+(j+1)%n;self.face((l,t,t+n,l+n),m,True)
    def ball(self,x,y,z,w,d,h,m,n=12,nl=7,tilt=0,noise=0,R=rng,smooth=True):
        i=len(self.v);self.v.append((x,y,z-h))
        for j in range(1,nl):
            f=j*pi/nl-pi/2
            for k in range(n):
                a=(k+(j%2)*.36)*tau/n+tilt
                fac=1+R.uniform(-noise,noise) if noise else 1
                self.v.append((x+w*cos(a)*cos(f)*fac,y+d*sin(a)*cos(f)*fac,z+h*sin(f)*fac))
        self.v.append((x,y,z+h));end=len(self.v)-1
        for k in range(n):
            u=i+1+k;v=i+1+(k+1)%n
            self.face((i,v,u),m,smooth)
            for j in range(nl-2):
                self.face((u,v,v+n,u+n),m,smooth);u+=n;v+=n
            self.face((u,v,end),m,smooth)
    def arcb(self,x,y,r0,r1,a,b,z,h,m,n=None,top=None):
        if a>b:a,b=b,a
        n=n or max(5,ceil((b-a)/3))
        ps=arc(x,y,max(.0001,r0),a,b,n);qs=arc(x,y,r1,a,b,n)
        start=len(self.v)
        for (u,v),(l,t) in zip(ps,qs):
            self.v.extend([(u,v,z),(l,t,z),(l,t,z+h),(u,v,z+h)])
        self.face((start,start+1,start+2,start+3),m)
        for j in range(n):
            i=start+j*4
            for k in range(4):
                l=i+k;t=i+(k+1)%4
                self.face((l,l+4,t+4,t),top if k==2 and top else m,False)
        i=start+n*4;self.face((i+3,i+2,i+1,i),m)
    def stripe(self,points,w,z,m,raised=.0,follow=False):
        p=strip(points,w)
        j=len(self.v)
        for a,b in p:
            for x,y in (a,b):self.v.append((x,y,z+((follow(x,y) if callable(follow) else height(x,y)) if follow else 0)))
        end=len(self.v)
        for i in range(j,end-2,2):
            self.face((i,i+1,i+3,i+2),m)
            if raised:
                for a,b in ((i,i+2),(i+3,i+1)):
                    x,y,c=self.v[a];u,v,d=self.v[b]
                    self.quad((x,y,c),(x,y,c-raised),(u,v,d-raised),(u,v,d),m)
        if STAGE>=4 and raised and end>j+2 and dist(points[0],points[-1])>.043:
            for a,b in [(j+1,j),(end-2,end-1)]:
                x,y,c=self.v[a];u,v,d=self.v[b]
                self.quad((x,y,c),(x,y,c-raised),(u,v,d-raised),(u,v,d),m)
    def finish(self,name,col,parent=None,bevel=0,center=None,prop=None):
        if not self.v:return
        if center is None:
            low=[min(p[j] for p in self.v) for j in range(3)]
            hi=[max(p[j] for p in self.v) for j in range(3)]
            center=((low[0]+hi[0])/2,(low[1]+hi[1])/2,low[2])
        x,y,z=center
        data=buildmesh(name,[(a-x,b-y,c-z) for a,b,c in self.v],self.f,self.mi,list(self.keys),self.sm)
        obj=locate(bpy.data.objects.new(name,data),col,center,parent)
        if bevel:
            mod=obj.modifiers.new('棱边柔化','BEVEL');mod.width=bevel;mod.segments=2 if bevel>.09 else 1;mod.limit_method='ANGLE';mod.angle_limit=.54
            mod.harden_normals=True;mod.use_clamp_overlap=True
        if prop:
            for k,v in prop.items():obj[k]=v
        if parent:obj['编号']=parent['编号']
        return obj
class Frame:
    def __init__(self,x,y,z=0,a=0):
        self.x=x;self.y=y;self.z=z;self.a=a
        self.c=cos(radians(a));self.s=sin(radians(a))
    def xy(self,x,y):return self.x+self.c*x-self.s*y,self.y+self.s*x+self.c*y
    def pt(self,x,y,z):return (*self.xy(x,y),self.z+z)
    def sub(self,x,y,z=0,a=0):return Frame(*self.pt(x,y,z),self.a+a)
    def box(self,g,x,y,z,w,d,h,m,top=None):g.box(*self.pt(x,y,z),w,d,h,m,self.a,top)
    def cyl(self,g,x,y,z,r,h,m,n=16,r2=None):g.cylinder(*self.pt(x,y,z),r,h,m,n,r2,self.a)
    def beam(self,g,p,q,w,h,m):g.beam(self.pt(*p),self.pt(*q),w,h,m)
    def rod(self,g,p,q,r,m,n=8,r2=None):g.rod(self.pt(*p),self.pt(*q),r,m,n,r2)
    def quad(self,g,points,m):g.plane([self.pt(*p) for p in points],m)
def pathlen(p):return sum(dist(u,v) for u,v in zip(p,p[1:]))
def along(p,spacing,start=None,end=0):
    t=spacing/2 if start is None else start
    length=pathlen(p)-end;travel=0
    for (x,y),(u,v) in zip(p,p[1:]):
        d=hypot(u-x,v-y)
        if d<1e-6:continue
        while t<=travel+d and t<=length:
            f=(t-travel)/d
            yield Frame(x+(u-x)*f,y+(v-y)*f,0,degrees(atan2(v-y,u-x)))
            t+=spacing
        travel+=d
def plainmass(u,m='clay'):
    c,pa=unitgroup(u)
    for i,b in enumerate(u.blocks):
        g=Mesh()
        z=b.z+u.base
        if len(b.ab)==6:g.arcb(*b.ab,z,b.h,m)
        else:g.prism(b.poly,z,b.h,m)
        g.finish(u.key+' · '+b.name,c,pa,.095 if b.h>1 else 0,prop={'高度估计':b.h,'阶段':'白模','层数参数':b.n})

