"""从本项目的 Blender 浏览网格，按 Blender 镜头在本地分块取景。

在项目根目录下，用 Windows 的 64 位 Python、Pillow 和 OpenGL 4.1 或以上运行。
用法范例
    python -B -X utf8 06_建模/导览/分块取景.py v24 全幅 100 3 1701 3072 B55 B58 B59 E24
    python -B -X utf8 06_建模/导览/分块取景.py v24 图册 60 2 1536 2560 A05 A06
    python -B -X utf8 06_建模/导览/分块取景.py v23 同向 81 3 1710 3000 B56 D47

依次为网格版本、工作子目录、分辨率百分比、每边放大倍数、图块边长、阴影贴图边长、机位编号。
均用 v24 相机。v23 数据只读自本仓库已有的 v23 标签，不下载外部内容。
输出至 工作/分块取景24。已有同名同尺寸结果会跳过，切换参数请用新子目录。
如需中断，在工作目录放置“暂停批量出图.txt”，本张完成后停止。

浏览网格共享顶点和实例，使用简化色卡。此处对各块单独计算方向光、接触阴影及天空，
保留重叠边并按整数像素拼合。远处小面按视距降级，透明度、反射和倒角与 Cycles 不同。
本工具只读导出的几何和机位，不能用来测量校园或替代 Blender 可编辑工程。
"""
from pathlib import Path
import base64,sys,os,json,hashlib,time,math,struct,zlib,ctypes as C
from math import sin,cos,tan,sqrt,radians
from ctypes import wintypes as W
from PIL import Image,ImageStat
if sys.platform!='win32' or C.sizeof(C.c_void_p)!=8:raise RuntimeError('需要 Windows 64 位环境')
root=Path(__file__).resolve().parents[2]
base=root/'工作'/'分块取景24'
if root!=Path.cwd().resolve() or root not in base.resolve().parents:raise RuntimeError('请在项目根目录运行')
def say(*s):print(*s,flush=True)
P,I,U,F,B,Z=C.c_void_p,C.c_int,C.c_uint,C.c_float,C.c_ubyte,C.c_int64
Cstr=C.c_char_p
def available():
    x=(C.c_ulonglong*8)(64)
    C.windll.kernel32.GlobalMemoryStatusEx(C.byref(x))
    return x[2]//1048576,x[4]//1048576
class PFD(C.Structure):
    _fields_=[('size',W.WORD),('version',W.WORD),('flags',U),('kind',B),('bits',B),('channels',B*11),('depth',B),('stencil',B),('aux',B),('layer',B),('reserved',B),('visible',U),('layerMask',U),('damage',U)]
assert C.sizeof(PFD)==40, C.sizeof(PFD)
def fn(d,n,ret,*args):
    t=getattr(d,n)
    t.restype=ret;t.argtypes=args
    return t
user,gdi,api=C.WinDLL('user32',use_last_error=True),C.WinDLL('gdi32',use_last_error=True),C.WinDLL('opengl32',use_last_error=True)
def init():
    global hwnd,dc,ctx
    say('before',available())
    if min(available())<650:raise RuntimeError('可用内存不足，保留已完成图像。')
    # Invisible local context. All drawing is to an offscreen framebuffer.
    hwnd=fn(user,'CreateWindowExW',P,U,C.c_wchar_p,C.c_wchar_p,U,I,I,I,I,P,P,P,P)(0,'STATIC','Mailu offscreen',0x80000000,0,0,16,16,None,None,None,None)
    if not hwnd:raise C.WinError(C.get_last_error())
    dc=fn(user,'GetDC',P,P)(hwnd)
    pf=PFD(C.sizeof(PFD),1,4|32,0,32);pf.depth=24
    idx=fn(gdi,'ChoosePixelFormat',I,P,P)(dc,C.byref(pf))
    if not idx or not fn(gdi,'SetPixelFormat',I,P,I,P)(dc,idx,C.byref(pf)):raise C.WinError(C.get_last_error())
    ctx=fn(api,'wglCreateContext',P,P)(dc)
    if not ctx or not fn(api,'wglMakeCurrent',I,P,P)(dc,ctx):raise C.WinError(C.get_last_error())
    get=fn(api,'glGetString',Cstr,U)
    say('GPU',get(0x1f02),get(0x1f01),available())
    if not get(0x1f02) or get(0x1f02)[:1]<b'4':raise RuntimeError('硬件不支持')
def close():
    if 'ctx'in globals()and ctx:
        fn(api,'wglMakeCurrent',I,P,P)(0,0)
        fn(api,'wglDeleteContext',I,P)(ctx)
    if 'dc'in globals()and dc:fn(user,'ReleaseDC',I,P,P)(hwnd,dc)
    if 'hwnd'in globals()and hwnd:fn(user,'DestroyWindow',I,P)(hwnd)
resolve=fn(api,'wglGetProcAddress',P,Cstr)
def use(name,ret,*args):
    label='gl'+name
    try:f=fn(api,label,ret,*args)
    except AttributeError:
        pos=resolve(label.encode('ascii'))
        if not pos or pos<100 or pos==P(-1).value:raise RuntimeError('Missing '+label)
        f=C.WINFUNCTYPE(ret,*args)(pos)
    globals()[name]=f
def ensure(step):
    e=GetError()
    if e:raise RuntimeError((step,hex(e)))


def initGL():
    use("GetError",U);use("GetString",Cstr,U);use("ClearColor",None,F,F,F,F)
    use("Clear",None,U);use("Viewport",None,I,I,I,I);use("ColorMask",None,B,B,B,B)
    use("Enable",None,U);use("Disable",None,U);use("Finish",None)
    use("GenVertexArrays",None,I,P);use("BindVertexArray",None,U)
    use("GenBuffers",None,I,P);use("BindBuffer",None,U,U);use("BufferData",None,U,Z,P,U);use("BufferSubData",None,U,Z,Z,P)
    use("EnableVertexAttribArray",None,U);use("VertexAttribPointer",None,U,I,U,B,I,P)
    use("VertexAttribDivisor",None,U,U);use("DrawElementsInstanced",None,U,I,U,P,I);use("DrawArrays",None,U,I,I)
    use("GenTextures",None,I,P);use("BindTexture",None,U,U);use("TexParameteri",None,U,U,I)
    use("TexImage2D",None,U,I,I,I,I,I,U,U,P);use("ActiveTexture",None,U)
    use("DeleteTextures",None,I,P);use("DeleteFramebuffers",None,I,P)
    use("GenFramebuffers",None,I,P);use("BindFramebuffer",None,U,U)
    use("FramebufferTexture2D",None,U,U,U,U,I);use("CheckFramebufferStatus",U,U)
    use("DrawBuffer",None,U);use("ReadBuffer",None,U);use("ReadPixels",None,I,I,I,I,U,U,P)
    use("PolygonOffset",None,F,F)
    use("CreateProgram",U);use("CreateShader",U,U);use("ShaderSource",None,U,I,P,P)
    use("CompileShader",None,U);use("AttachShader",None,U,U);use("LinkProgram",None,U)
    for kind in ["Program","Shader"]:
        use("Get"+kind+"iv",None,U,U,P);use("Get"+kind+"InfoLog",None,U,I,P,P)
    use("UseProgram",None,U);use("GetUniformLocation",I,U,Cstr)
    use("Uniform1i",None,I,I);use("Uniform1f",None,I,F);use("Uniform2f",None,I,F,F)
    use("Uniform3f",None,I,F,F,F);use("Uniform4f",None,I,F,F,F,F);use("UniformMatrix4fv",None,I,I,B,P)
    Disable(0x0bd0)
    ensure('GL')
def checked(num,source=False):
    result=I(0);fn=GetShaderiv if source else GetProgramiv
    fn(num,0x8b81 if source else 0x8b82,C.byref(result))
    if result.value==0:
        msg=C.create_string_buffer(2048)
        fn=GetShaderInfoLog if source else GetProgramInfoLog
        fn(num,len(msg),None,msg)
        raise RuntimeError(msg.value)
def program(vertex,frag):
    p=CreateProgram()
    for tp,src in [(0x8b31,vertex),(0x8b30,frag)]:
        text=Cstr(('#version 410 core\n'+src).encode('utf8'))
        s=CreateShader(tp)
        ShaderSource(s,1,C.byref(text),None);CompileShader(s);checked(s,True);AttachShader(p,s)
    LinkProgram(p);checked(p);ensure("program");return p
def setVars(p,**values):
    UseProgram(p)
    for key,v in values.items():
        loc=GetUniformLocation(p,key.encode())
        if loc<0:continue
        if isinstance(v,int):Uniform1i(loc,v)
        elif isinstance(v,float):Uniform1f(loc,v)
        elif len(v)==16:UniformMatrix4fv(loc,1,True,(F*16)(*v))
        else:globals()['Uniform%df'%len(v)](loc,*v)
def alloc(func):
    v=U();func(1,C.byref(v));return v.value
def bindtex(unit,tex):
    ActiveTexture(33984+unit);BindTexture(3553,tex)
def tex(w,h,depth=False,data=None):
    t=alloc(GenTextures);bindtex(0,t)
    for p,v in ((10241,9728),(10240,9728),(10242,33071),(10243,33071)):TexParameteri(3553,p,v)
    TexImage2D(3553,0,0x8cac if depth else 32856,w,h,0,6402 if depth else 6408,5126 if depth else 5121,data)
    ensure("tex");return t
def target(w,h,style):
    f=alloc(GenFramebuffers);BindFramebuffer(36160,f);z=c=0
    if style!='final':
        z=tex(w,h,True);FramebufferTexture2D(36160,0x8d00,3553,z,0)
    if style!='shadow':
        c=tex(w,h);FramebufferTexture2D(36160,36064,3553,c,0)
    else:DrawBuffer(0);ReadBuffer(0)
    assert CheckFramebufferStatus(36160)==36053
    BindFramebuffer(36160,0);return f,z,c
def freeFbo(t):
    BindFramebuffer(36160,0)
    for v in t[1:]:
        if v:DeleteTextures(1,C.byref(U(v)))
    DeleteFramebuffers(1,C.byref(U(t[0])))
def streamParts(path):
    d=zlib.decompressobj(31)
    with path.open('rb')as f:
        for l in f:
            if l.startswith(b'"'):
                yield d.decompress(base64.b64decode(l))
    assert d.eof and not d.unused_data
def loadModel(path,ver):
    it=iter(streamParts(path));p=0;buffer=bytearray();raw=hashlib.sha256()
    def read(n,geom=True):
        nonlocal buffer,p
        if len(buffer)-p<n:
            buffer=buffer[p:];p=0
            while len(buffer)<n:buffer.extend(next(it))
        a=bytes(buffer[p:p+n]);p+=n
        if geom:raw.update(a)
        return a
    n=int.from_bytes(read(4,False),'little')
    data=json.loads(read(n,False));read((-n)%4,False)
    assert data['tag']==ver
    col=bytes(y for x in data['colors']for y in x)
    pal=tex(len(col)//4,1,False,col)
    groups=[];off=0
    for j,(vo,num,io,wide,counts,slots)in enumerate(data['meshes']):
        assert (0<=vo-off<=3)and io-vo==8*num
        read(vo-off);vao=alloc(GenVertexArrays);BindVertexArray(vao)
        within=wide*counts[0]*3
        for tgt,size in ((34962,8*num),(34963,within)):
            BindBuffer(tgt,alloc(GenBuffers));BufferData(tgt,size,read(size),35044)
        EnableVertexAttribArray(0);VertexAttribPointer(0,4,5123,False,8,0)
        inst=alloc(GenBuffers);BindBuffer(34962,inst)
        BufferData(34962,52*len(slots),None,35048)
        for i in range(4):
            EnableVertexAttribArray(i+1);VertexAttribPointer(i+1,4 if i<3 else 1,5126,False,52,i*16)
            VertexAttribDivisor(i+1,1)
        batch=[(struct.pack('<13f',*m,float(flag)),c,r,sc,mask,flag)for m,c,r,sc,mask,flag,k in slots]
        groups.append((vao,inst,counts,5123 if wide==2 else 5125,batch))
        off=io+within
        if j%182==0:
            ensure('upload');Finish()
            if min(available())<290:raise RuntimeError('暂缓出图')
    assert off==data['bytes']and len(buffer)==p and next(it,None)is None
    if ver=='v24':
        assert raw.hexdigest()=='99a7fd3f4e12764f0f94c08c3a5511be5208f9f3002903594fd6928d9b0fc2cf'
    Finish();ensure('model');say('data',len(groups),off,available())
    BindVertexArray(0)
    return pal,groups,data['levels']


def plus(v,w,q=1.):return tuple(a+q*b for a,b in zip(v,w))
def mul(v,s):return tuple(x*s for x in v)
def dot(v,w):return v[0]*w[0]+v[1]*w[1]+v[2]*w[2]
def unit(v):return mul(v,1./math.sqrt(dot(v,v)))
def cross(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def computeCamera(key,q,w,h):
    a,b,t=map(radians,q['a'])
    u=sin(b);v=cos(b);c=cos(a);s=sin(a)
    r=(c,s,0);up=(-s*u,c*u,v);D=(-s*v,c*v,-u)
    R=plus(mul(r,cos(t)),up,sin(t));T=plus(mul(up,cos(t)),r,-sin(t))
    flat=q['flat'];p=q['p'];size=max(q['w'],q['h']);lens=1/q['s']if flat else q['s']/36
    sx=2*size*q['x']/q['w'];sy=2*size*q['y']/q['h'];fx=2*size*lens/q['w'];fy=2*size*lens/q['h']
    proj=(sx,sy,fx,fy)
    section={'W05':72.4-14.7,'W07':72.4-10.134,'S12':52.42,'S13':52.42,'S14':52.42,'S15':52.42,'S16':54.17,'S17':54.17}
    near=section.get(key,.8)if flat else (1.15 if key=='S02'else .086 if key=='S09'else max(.15,(p[2]-48)*.28))
    far=7800.;n=1. if flat else 0.;L=(0.,0.,0.)if flat else D
    X=plus(mul(R,fx),L,-sx);Y=plus(mul(T,fy),L,-sy)
    Z=mul(D,(2 if flat else far+near)/(far-near))
    z=-((far+near if flat else 2*far*near)/(far-near))
    m=(*X,-dot(p,X)-sx*n,*Y,-dot(p,Y)-sy*n,*Z,-dot(p,Z)+z,*L,-dot(p,L)+n)
    fr=[]
    for vec in [0,4,8]:
        for k in [-1,1]:
            a=plus(m[12:16],m[vec:vec+4],k)
            if dot(a,a)>1e-8:fr.append(mul(a,1/sqrt(dot(a,a))))
    center=max(1.5,min(1750,(p[2]-6)/max(.07,-D[2])))
    if flat:width=1/lens
    else:
        if p[2]<25: center=min(12+lens*6,center)
        width=center/lens
    if key in ('B55','B56','B60','D47','D44'):center=math.dist(p,[139.2,576.1,7.5]) if key!='D44'else 11
    return m,fr,proj,(R,T,D),p,(near,far,n),plus(p,D,center),width
def sunview(mid,wide,day):
    S=unit((.48,-.60,.71) if day else (-.50,-.45,.68))
    r=unit(cross((0,0,1),S));u=cross(S,r);size=min(1975,max(44,wide*1.62+30))
    X=mul(r,2/size);Y=mul(u,2/size);Z=mul(S,-1/1900)
    m=(*X,-dot(mid,X),*Y,-dot(mid,Y),*Z,-dot(mid,Z),0.,0.,0.,1.)
    fr=[(*mul(a,k),size*.5-k*dot(mid,a))for a in (r,u)for k in(-1,1)]
    return m,fr,S,size
def draw(groups,cam,layer,frustum,levels,limit=0,shadow=False):
    tri=count=0
    for vao,inst,bins,itype,slots in groups:
        visible=[];sc=1e8
        for matrix,(x,y,z),radius,scale,mask,flag in slots:
            if not (mask&layer):continue
            for a,b,c,d in frustum:
                if a*x+b*y+c*z+d < -radius-.06:break
            else:
                visible.append(matrix)
                if limit:
                    if cam:
                        p,axis=cam
                        at=max(.35,(x-p[0])*axis[0]+(y-p[1])*axis[1]+(z-p[2])*axis[2]-radius)
                    else:at=1.
                    sc=min(sc,scale/at)
        if not visible:continue
        i=0
        if limit:
            minArea=(limit/sc)**2*((.035 if shadow else .007)if flag else (.001 if shadow else .00038))
            while i<len(levels)and levels[i]<minArea:i+=1
            if flag:
                while i and bins[i]<100:i-=1
        if not bins[i]:continue
        packed=b''.join(visible)
        BindVertexArray(vao);BindBuffer(34962,inst)
        BufferSubData(34962,0,len(packed),packed)
        DrawElementsInstanced(4,bins[i]*3,itype,None,len(visible))
        tri+=bins[i]*len(visible);count+=len(visible)
    BindVertexArray(0)
    ensure('draw')
    return tri,count
VS="""
layout(location=0) in vec4 a;
layout(location=1) in vec4 x;layout(location=2) in vec4 y;
layout(location=3) in vec4 z;layout(location=4) in float leaf;
uniform mat4 vp;uniform vec3 origin;uniform vec4 tile;
out vec3 world; flat out vec2 mat;
void main(){
 vec4 v=vec4(a.xyz/65535.,1.);
 world=vec3(dot(x,v),dot(y,v),dot(z,v));mat=vec2(a.w,leaf);
 gl_Position=vp*vec4(world,1.);
 gl_Position.xy=gl_Position.xy*tile.xy+tile.zw*gl_Position.w;
}"""
DF="""
in vec3 world;uniform vec4 trim;
void main(){if(dot(vec4(world,1.),trim)<0.)discard;}
"""
NOISE="""
float h2(vec2 p){
 vec3 q=fract(p.xyx*vec3(.1031,.1030,.0973));
 q+=dot(q,q.yzx+33.33);
 return fract((q.x+q.y)*q.z);
}
float valueNoise(vec2 p){
 vec2 i=floor(p);vec2 f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);
}
vec3 horizon(vec3 dir){
 float y=clamp(dir.z,0.,1.);
 vec3 color=mix(vec3(.84,.89,.916),vec3(.34,.62,.86),pow(y,.76));
 vec2 p=dir.xy/(max(.0,dir.z)+.095)*1.87+vec2(4.8,12.41);
 float f=.0,w=.47;
 for(int j=0;j<6;++j){f+=valueNoise(p)*w;p=p*2.01+4.6;w*=.536;}
 return mix(color,vec3(.991,.983,.965),smoothstep(.406,.766,f)*smoothstep(-.05,.20,dir.z)*.84);
}
"""
FS=NOISE+"""
in vec3 world; flat in vec2 mat;
out vec4 color;
uniform mat4 lamp;uniform sampler2D palette;
uniform sampler2D shadowMap;
uniform vec3 sun,eye,axis;uniform float flatview;
uniform float cover,bias;
float visibility(float lum) {
 vec3 s=(lamp*vec4(world,1.)).xyz*.5+.5;
 if(any(lessThan(s.xy,vec2(.004)))||any(greaterThan(s.xy,vec2(.996))))return 1.;
 float t=s.z-bias*(.78+1.65*(1.-lum));float v=0.;
 float ang=h2(gl_FragCoord.xy)*6.2832;
 for(int i=0;i<12;i++){
  float r=sqrt(float(i)+.3)*.46;
  vec2 q=vec2(cos(ang),sin(ang))*r*cover;
  v+=step(t,texture(shadowMap,s.xy+q).r);ang+=2.39996;
 }
 return v/12.;
}
void main(){
 vec3 view=flatview>.5?-axis:normalize(eye-world);
 vec3 norm=cross(dFdx(world),dFdy(world));
 vec3 N=dot(norm,norm)>1.e-18?normalize(norm):view;
 if(dot(N,view)<0.)N=-N;
 vec4 sampleColor=texelFetch(palette,ivec2(int(mat.x+.5),0),0);
 vec3 base=sampleColor.rgb;
 int kind=int(sampleColor.a*255.+.5);
 float sunD=max(0.,dot(N,sun));float up=.5+.5*N.z;
 float direct=visibility(sunD);float key=sunD*direct;
 vec3 ambient=mix(vec3(.486,.481,.469),vec3(.806,.86,.935),up);
 float noise=h2(floor(gl_FragCoord.xy))-.5;
 vec3 result=base*(ambient+vec3(.482,.459,.39)*key)*(1.+.023*noise);
 if(kind==1||mat.y>0.){
  result=base*(vec3(.674,.715,.711)+vec3(.18,.19,.196)*up+vec3(.162,.149,.124)*direct+.228*key);
 }else if(kind==2||kind==3){
  float f=1.-clamp(dot(N,view),0.,1.);
  vec3 refl=reflect(-view,N);
  vec3 col=mix(vec3(.286,.385,.467),horizon(refl),smoothstep(-.19,.14,refl.z));
  result=mix(result,col,.107+.41*f*f);
  float spec=max(dot(refl,sun),0.);
  result+=vec3(.26)*pow(spec,77.)*direct;
  if(kind==3&&mod(gl_FragCoord.x+gl_FragCoord.y,2.)>.9)discard;
 }
 // 补足浏览网格中的近似色带，压住大面积平顶和浅色地砖的高光。
 if(kind==1||mat.y>.5){
  float canopy=valueNoise(world.xy*.59+world.zz*.35)*.64+valueNoise(world.xz*2.95+world.yy*.78)*.36;
  result*=vec3(.94,.96,.92)*(.80+.34*canopy);
 }else if(N.z>.78){
  float grain=(valueNoise(world.xy*.72)+.47*valueNoise(world.xy*3.9)+.38*valueNoise(world.xy*12.))-.93;
  result*=1.+.052*grain;
 }
 result=mix(vec3(dot(result,vec3(.282,.63,.088))),result,.94);
 vec3 excess=max(result-.63,vec3(0.));
 result=min(result,vec3(.63))+.27*(1.-exp(-excess/.32));
 color=vec4(clamp(result,0.,1.),1.);
}"""


QV="""
out vec2 uv;
void main(){
 vec2 pos=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);
 gl_Position=vec4(pos,0.,1.);uv=pos*.5+.5;
}"""
QF=NOISE+"""
in vec2 uv;
out vec4 color;
uniform sampler2D screenZ,screenC;
uniform vec3 distArgs;
uniform vec4 proj,tile;
uniform vec3 R,T,D;
uniform vec2 pixels;
uniform float tone;
vec2 original(vec2 tc){return (tc*2.-1.-tile.zw)/tile.xy;}
float depth(float z){
 float a=distArgs.x,b=distArgs.y;
 return distArgs.z>.5?mix(a,b,z):a*b/(b-z*(b-a));
}
vec3 at(vec2 tc,float z){
 vec2 offs=(original(tc)+proj.xy)/proj.zw;
 return vec3(offs*(distArgs.z>.5?1.:z),z);
}
float ambient(vec2 tc,float z){
 vec3 p=at(tc,z);
 vec3 n=cross(dFdx(p),dFdy(p));
 if(dot(n,n)<1.e-18)return 1.;
 n=normalize(n);
 if(n.z>0.)n=-n;
 vec2 inc=1./pixels;
 float px=max(.00041,2.*(distArgs.z>.5?1.:z)/(pixels.x*proj.z*tile.x));
 float size=clamp(1.4/px,4.,29.);
 float radius=px*size;
 float a=h2(tc*pixels)*6.28318;
 float sum=0.;
 for(int i=0;i<16;i++){
  float s=fract((float(i)+.5)/16.);
  vec2 q=tc+vec2(cos(a),sin(a))*(1.35+size*s*s)*inc;
  float tz=depth(texture(screenZ,q).r);
  vec3 d=at(q,tz)-p;
  float r=length(d);
  if(r>.00005&&r<radius*1.9){
   float diff=max(0.,dot(n,d/r)-.098);
   sum+=diff*(1.-smoothstep(.18,1.9,r/radius));
  }
  a+=2.39996;
 }
 return clamp(1.-sum*.095,.51,1.);
}
void main(){
 vec2 offset=(original(uv)+proj.xy)/proj.zw;
 vec3 ray=distArgs.z>.5?D:normalize(D+R*offset.x+T*offset.y);
 float f=texture(screenZ,uv).r;
 float z=depth(f);
 float occ=ambient(uv,z);
 if(f>=1.){
   vec3 low=mix(vec3(.805,.812,.826),vec3(.873,.873,.883),smoothstep(-.20,.00,ray.z));
   color=vec4(mix(low,horizon(ray),smoothstep(-.075,.12,ray.z)),1.);
   return;
 }
 vec3 rgb=texture(screenC,uv).rgb;
 float far=distArgs.z>.5?0.:max(0.,z-138.);
 float fog=1.-exp(-.000205*far);
 rgb=mix(rgb*occ,vec3(.82,.843,.866),fog*.65);
 rgb=rgb*(1.055*tone)-.015;
 color=vec4(rgb,1.);
}"""
def prepare():
    global prog,shadow,final,fullquad
    prog=program(VS,FS)
    shadow=program(VS,DF)
    final=program(QV,QF)
    fullquad=alloc(GenVertexArrays)
    ensure("passes")
def makeTile(sx,sy,cw,ch,w,h):
    return w/cw,h/ch,(w-cw-2*sx)/cw,(h-ch-2*sy)/ch
def capture(key,q,scene,bw,bh,spp=2,dim=1152,sm=2304):
    clock=time.monotonic()
    if min(available())<330:raise RuntimeError('暂缓大图')
    palette,groups,levels=scene
    w,h=bw*spp,bh*spp;layer=q['layer'];m,fr,proj,axes,p,dist,mid,wide=computeCamera(key,q,w,h)
    R,T,D=axes
    lamp,sfr,S,size=sunview(mid,wide,key in 'B55 B56 B57 B59 B60 D42 D43 D44 D45 D46 D47 D48'.split())
    near,far,flat=dist
    trim=(0.,0.,0.,1.) if near<=1 or not flat else (*D,-dot(p,D)-near)
    smf=target(sm,sm,'shadow')
    BindFramebuffer(36160,smf[0]);Viewport(0,0,sm,sm)
    Enable(2929);Enable(32823);PolygonOffset(1.12,1.)
    Clear(256)
    setVars(shadow,vp=lamp,tile=(1,1,0,0),trim=trim)
    drawn=draw(groups,None,layer,sfr,levels,size/sm,True)
    Disable(32823);Finish();ensure('shadows')
    if min(available())<250:raise RuntimeError('暂缓')
    color=Image.new('RGB',(bw,bh))
    # Keep a border for local depth coverage and downsampling.
    margin=14*spp
    width=((min(dim,w)+spp-1)//spp)*spp
    height=((min(dim,h)+spp-1)//spp)*spp
    rw,rh=width+2*margin,height+2*margin
    main=target(rw,rh,'data');output=target(rw,rh,'final')
    arr=C.create_string_buffer(rw*rh*4)
    for cy in range(0,h,height):
        for cx in range(0,w,width):
            tile=makeTile(cx-margin,cy-margin,rw,rh,w,h)
            BindFramebuffer(36160,main[0]);Viewport(0,0,rw,rh);Enable(2929)
            ClearColor(.85,.86,.85,1.);Clear(16384|256)
            setVars(prog,vp=m,tile=tile,eye=p,axis=D,flatview=flat,lamp=lamp,palette=0,shadowMap=1,sun=S,cover=1./sm,bias=.43*size/(3800*sm))
            bindtex(0,palette);bindtex(1,smf[1])
            issues=draw(groups,None if flat else (p,D),layer,fr,levels,0 if key in ('B56','D47','D46') else 2/(w*proj[2]))
            Disable(2929)
            BindFramebuffer(36160,output[0]);Viewport(0,0,rw,rh);Clear(16384)
            bindtex(0,main[2]);bindtex(1,main[1])
            setVars(final,screenC=0,screenZ=1,R=R,T=T,D=D,proj=proj,tile=tile,distArgs=dist,pixels=(rw,rh),tone=1.)
            BindVertexArray(fullquad)
            DrawArrays(4,0,3);BindVertexArray(0);ensure('resolve')
            Finish()
            ReadPixels(0,0,rw,rh,6408,5121,arr);ensure('readback')
            nw=min(width,w-cx);nh=min(height,h-cy)
            im=Image.frombuffer('RGBA',(rw,rh),arr,'raw','RGBA',0,1).convert('RGB')
            if spp>1:im=im.resize((rw//spp,rh//spp),Image.Resampling.LANCZOS)
            b=margin//spp
            color.paste(im.crop((b,b,b+nw//spp,b+nh//spp)),(cx//spp,cy//spp))
            if min(available())<170:raise RuntimeError('暂停')
    freeFbo(main);freeFbo(output);freeFbo(smf)
    Finish();ensure('finish')
    img=color.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    sd=ImageStat.Stat(img.convert('L')).stddev[0]
    assert sd>3.5,(key,sd)
    say(key,bw,bh,issues,drawn,round(time.monotonic()-clock,2),round(sd,3),available())
    return img
def datafile(ver):
    import subprocess
    if ver not in ('v23','v24'):raise ValueError(ver)
    meta=json.loads((root/'05_核对'/ver/'三维浏览数据.json').read_text('utf-8-sig'))
    shot=json.loads((root/'05_核对'/('重开检查_'+ver+'.json')).read_text('utf-8-sig'))
    if not shot['pass']or shot['sha256']!=meta['原件SHA256']:
        raise ValueError('网页数据与该版工程记录不匹配')
    if ver=='v24':source=root/'07_三维/校区数据.js'
    else:
        source=base/'前版.js'
        if not source.exists():
            with source.open('xb') as out:
                subprocess.run(['git','show','v23:07_三维/校区数据.js'],stdout=out,check=True)
    h=hashlib.sha256()
    with source.open('rb')as f:
        for a in iter(lambda:f.read(1048576),b''):h.update(a)
    if h.hexdigest()!=meta['浏览数据SHA256']:
        raise ValueError('请核对浏览网格版本')
    return source
def main():
    ver,group,pct,samples,tile,shadow,*names=sys.argv[1:]
    if not group.replace('_','').isalnum() or ver not in ('v23','v24'):raise ValueError('版本或目录不符')
    if not names or not(10<=int(pct)<=100 and 1<=int(samples)<=4 and 256<=int(tile)<=3072 and 512<=int(shadow)<=4096):
        raise ValueError('请检查画幅、放大倍数、分块参数和镜号')
    folder=base/group
    if folder.resolve().parent!=base:raise ValueError('工作子目录已被重定向')
    folder.mkdir(exist_ok=True,parents=True)
    assert folder.resolve().parent==base
    cams=json.loads((root/'07_三维/原机位.js').read_text('utf8').split('=',1)[1].strip().rstrip(';'))['frames']
    assert len(cams)==625 and all(k in cams for k in names)
    init();initGL();prepare()
    scene=loadModel(datafile(ver),ver)
    for key in names:
        q=cams[key]
        if (root/'工作/暂停批量出图.txt').is_file():break
        bw,bh=int(q['w']*int(pct)/100),int(q['h']*int(pct)/100)
        dst=folder/(key+'_立体检查.png')
        if dst.is_symlink() or dst.resolve().parent!=folder:raise ValueError('输出地址不符')
        if dst.is_file():
            with Image.open(dst)as f:
                if f.size==(bw,bh):continue
        img=capture(key,q,scene,bw,bh,int(samples),int(tile),int(shadow))
        img.save(dst,format="PNG",compress_level=3)
if __name__=='__main__':
    try:main()
    finally:close()
