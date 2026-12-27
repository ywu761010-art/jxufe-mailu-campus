"""新民广场十二生肖。P25_06 可看见马、盘蛇及同侧部分雕像；遮挡面按石雕语汇推定。
半圆方向取 U02。主体可选统一铜色试样，材质与顺序均不视为实测。
每块方座以底心为原点，动物为其子物体。局部 -X 为面向弧心的一侧。
"""
from modules import *
import s7_layout as L
BODY='生肖表面'
CUT='雕刻阴线'
BASE='生肖台石'
LIP='生肖座沿'
EYE='雕刻凹目'
def finishes():
    palette.update({BODY:'b5b4a6',CUT:'7f7e71',BASE:'a09d93',LIP:'bbb8ae',EYE:'46463f','座下阴缝':'5f5e58'})
    m=mat(BODY)
    m['参照']='P25_06 浅灰色调。U02 称铜像，校方 2024-02-07 使用石像龙一词。表面与内芯未实测。'
    m['试色']='着色器编辑器内把“铜色比例”设为 1。实体模式使用原始色卡。'
    n=m.node_tree.nodes;link=m.node_tree.links.new;b=n.get('Principled BSDF')
    def node(t,x,y):
        u=n.new('ShaderNode'+t);u.location=(x,y);return u
    t=node('TexCoord',-1130,0);no=node('TexNoise',-880,20);ramp=node('ValToRGB',-618,25)
    no.inputs['Scale'].default_value=4.8;no.inputs['Detail'].default_value=5.4;no.inputs['Roughness'].default_value=.69
    link(t.outputs['Object'],no.inputs['Vector']);link(no.outputs['Fac'],ramp.inputs[0])
    colors=ramp.color_ramp.elements
    colors[0].color=rgbhex('8e8c78');colors[0].position=.25
    colors[1].color=rgbhex('d7d5c9');colors[1].position=.75
    bronze=node('ValToRGB',-618,299)
    colors=bronze.color_ramp.elements
    colors[0].color=rgbhex('435f58');colors[0].position=.26
    colors[1].color=rgbhex('aa8151');colors[1].position=.72
    colors.new(.49).color=rgbhex('805e40')
    link(no.outputs['Fac'],bronze.inputs[0])
    choice=node('Value',-620,566);choice.name='铜色比例';choice.label='铜色比例   0 浅灰    1 旧铜';choice.width=226;choice.outputs[0].default_value=0.
    mix=node('MixRGB',-285,209);link(choice.outputs[0],mix.inputs[0]);link(ramp.outputs[0],mix.inputs[1]);link(bronze.outputs[0],mix.inputs[2])
    link(mix.outputs[0],b.inputs['Base Color'])
    metal=node('Math',-290,461);metal.operation='MULTIPLY';metal.inputs[1].default_value=.71;link(choice.outputs[0],metal.inputs[0]);link(metal.outputs[0],b.inputs['Metallic'])
    bump=node('Bump',-289,-134);bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.014
    link(no.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],b.inputs['Normal'])
    b.inputs['Roughness'].default_value=.56
    mat(BASE).node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.89

def rounded(seq,frac=.145):
    # 每个转角用四点二次曲线切圆角，保留刻面上的笔直边缘。
    a=[Vector(v)for v in seq];out=[]
    for j,p in enumerate(a):
        l=a[j-1]-p;r=a[(j+1)%len(a)]-p
        dist=min(.082,min(l.length,r.length)*frac)
        l=p+l.normalized()*dist;r=p+r.normalized()*dist
        for k in range(4):
            f=k/3;out.append((1-f)**2*l+2*f*(1-f)*p+f*f*r)
    return out

class Carving(Mesh):
    def dot(self,x,y,z,w,d,h,key=BODY):
        self.ball(x,y,z,w,d,h,key,18,12)
    def slab(self,seq,d,y=0,frac=.31,b=.027,key=BODY):
        # 截面在 XZ 平面，两侧作小圆边。正负两面有独立的窄雕纹。
        ps=rounded(seq,frac)
        if sum(p.x*q.y-p.y*q.x for p,q in zip(ps,ps[1:]+ps[:1]))<0:ps.reverse()
        n=len(ps);start=len(self.v)
        slopes=[]
        for j,p in enumerate(ps):
            v=((p-ps[j-1]).normalized()+(ps[(j+1)%n]-p).normalized()).normalized()
            radius=min(b,min((p-ps[j-1]).length,(ps[(j+1)%n]-p).length)*3.15)
            slopes.append(Vector((-v.y,v.x))*radius)
        for i,(dy,s) in enumerate(((-d,1),(-d+b*.29,.29),(-d+b,0),(d-b,0),(d-b*.29,.29),(d,1))):
            j0=len(self.v)
            for p,r in zip(ps,slopes):
                q=p+r*s;self.v.append((q.x,y+dy,q.y))
            if i==0:continue
            for j in range(n):
                u=j0+j;v=j0+(j+1)%n
                self.face((u-n,u,v,v-n),key,True)
        self.face(range(start,start+n),key)
        self.face(range(start+6*n-1,start+5*n-1,-1),key)
    def line(self,seq,r=.015,key=BODY,smooth=3,roundness=1.,ns=10):
        # Catmull–Rom 插值和沿切向传递的截面。直径可变，如尾、角、盘曲的蛇身。
        a=[Vector((p[0],p[1],p[2],p[3] if len(p)==4 else r))for p in seq];pts=[]
        for j,q in enumerate(a[:-1]):
            p=a[max(0,j-1)];u=a[j+1];v=a[min(j+2,len(a)-1)]
            for ix in range(smooth):
                t=ix/smooth
                pts.append((2*q+(u-p)*t+(2*p-5*q+4*u-v)*t*t+(3*q-3*u+v-p)*t**3)*.5)
        pts.append(a[-1])
        side=Vector((0,1,0));base=len(self.v)
        for j,p in enumerate(pts):
            tangent=(pts[min(j+1,len(pts)-1)].xyz-pts[max(j-1,0)].xyz).normalized()
            side=side-tangent*side.dot(tangent)
            if side.length<.0001:side=tangent.orthogonal()
            side.normalize();up=tangent.cross(side)
            for k in range(ns):
                theta=tau*k/ns
                v=p.xyz+(side*cos(theta)+up*(sin(theta)*roundness))*max(.002,p[3])
                self.v.append(tuple(v))
            if j==0:continue
            for k in range(ns):
                x=base+j*ns+k;y=base+j*ns+(k+1)%ns
                self.face((x-ns,y-ns,y,x),key,True)
        self.face(range(base+ns-1,base-1,-1),key);self.face(range(len(self.v)-ns,len(self.v)),key)
    def groove(self,seq,d,r=.012,key=CUT):
        for s in (-1,1):self.line([(x,(d-.004)*s,h)for x,h in seq],r,key,3,1.,7)
    def eyes(self,x,d,z,r=.034):
        for s in (-1,1):
            self.dot(x,s*d,z,r*1.35,r*.4,r*.89,CUT)
            self.dot(x-r*.18,s*(d+.008),z,r*.76,r*.39,r*.66,EYE)
    def scroll(self,x,z,d,r=.117):
        pts=[(x+r*(1-k/44)*cos(k*.26),z+r*(1-k/44)*sin(k*.26)) for k in range(38)]
        self.groove(pts,d,.0095)
    def horse(self):
        # P25_06 马首、鬃线、直立前腿及回纹。另一侧和尾部外推。
        self.slab([(-.63,1.07),(-.728,1.19),(-.701,1.39),(-.55,1.68),(-.328,1.776),(-.079,1.631),(.138,1.285),(.363,1.188),(.518,1.06),(.55,.805),(.39,.609),(.071,.545),(-.195,.53),(-.4,.64),(-.427,.88),(-.316,1.36),(-.432,1.431),(-.534,1.143)],.196,b=.044)
        for s in (-1,1):
            self.slab([(-.466,1.71),(-.396,1.933),(-.273,1.821),(-.247,1.701)],.057,.124*s)
            for x,z in [(-.159,1.098),(.345,.99)]:
                self.slab([(x-.155,z),(x+.128,z+.063),(x+.121,.658),(x+.048,.33),(x+.081,.016),(x-.266,.016),(x-.261,.119),(x-.145,.235),(x-.121,.596)],.101,.149*s,b=.022)
                self.line([(x-.106,s*.251,.883),(x+.043,s*.251,.946),(x+.043,s*.251,.706),(x-.068,s*.251,.684),(x-.064,s*.251,.817)],.011,CUT,2)
                self.line([(x-.112,s*.25,.644),(x-.055,s*.25,.445),(x-.098,s*.25,.22),(x-.204,s*.25,.136)],.01,CUT)
        self.line([(.477,0,1.08,.115),(.654,0,.889,.102),(.576,0,.508,.101),(.638,0,.269,.084),(.531,0,.095,.034)])
        self.eyes(-.537,.196,1.553,.039)
        for s in (-1,1):
            self.dot(-.703,.103*s,1.236,.026,.031,.051,CUT)
            self.dot(-.712,.103*s,1.249,.018,.022,.039,EYE)
            self.line([(-.577,s*.193,1.601),(-.527,s*.205,1.619),(-.452,s*.196,1.599)],.012,CUT)
            self.line([(-.641,s*.178,1.119),(-.608,s*.169,1.091),(-.563,s*.133,1.10)],.012,CUT)
            self.line([(-.24,s*.184,1.683),(-.132,s*.193,1.569),(-.003,s*.195,1.393),(.161,s*.196,1.237)],.012,CUT)
        self.groove([(-.691,1.303),(-.588,1.267),(-.542,1.179),(-.568,1.106)],.196,.017)
        self.groove([(-.397,1.657),(-.355,1.436),(-.261,1.348),(-.068,1.246),(.015,1.19)],.196)
        self.groove([(-.22,1.645),(-.147,1.513),(.098,1.217),(.311,1.152)],.196)
        self.groove([(-.322,1.407),(-.063,1.541),(.018,1.419),(-.14,1.301)],.196)
        self.groove([(-.352,1.161),(-.23,1.131),(-.207,1.227),(-.276,1.214)],.196)
        self.scroll(.161,1.064,.196,.095)
    def snake(self):
        pts=[]
        for i in range(57):
            p=i/56;ang=p*math.tau*2.50+1.64
            pts.append((.523*cos(ang)*(1-.22*p),.336*sin(ang)*(1-.23*p),.14+.807*p-(.061+.051*p)*cos(ang+.16),.148 if i>4 else .053+i*.022))
        pts.extend([(.284,-.022,1.036,.117),(.094,-.02,1.195,.124),(-.008,-.044,1.454,.13),(-.183,-.069,1.512,.146),(-.286,-.071,1.519,.128)])
        self.line(pts,smooth=3,ns=21)
        self.slab([(-.493,1.512),(-.402,1.614),(-.211,1.658),(-.08,1.575),(-.151,1.427),(-.397,1.419)],.152,y=-.06,b=.036)
        self.dot(-.333,-.213,1.556,.029,.013,.025,EYE)
        self.dot(-.333,.094,1.556,.029,.013,.025,EYE)
        for s in (-1,1):self.line([(-.47,-.06+s*.152,1.486),(-.334,-.06+s*.152,1.487),(-.274,-.06+s*.152,1.505)],.009,CUT)
        self.dot(0,0,.116,.576,.404,.152)
        self.dot(.009,0,.393,.444,.274,.27)
        self.dot(.104,-.021,.618,.354,.202,.21)
    def dragon(self):
        self.line([(.566,.139,.127,.064),(.44,-.15,.17,.126),(.21,-.2,.48,.197),(-.138,-.169,.691,.164),(-.215,.068,.413,.19),(.065,.146,.233,.147),(.342,.143,.73,.151),(.13,0,1.011,.169),(-.029,0,1.231,.211)],smooth=6,ns=18)
        self.slab([(-.667,1.168),(-.713,1.31),(-.552,1.371),(-.35,1.358),(-.281,1.469),(.071,1.482),(.22,1.297),(.032,1.059),(-.413,1.047),(-.411,1.128),(-.18,1.173)],.203,frac=.19)
        for s in (-1,1):
            self.line([(-.082,s*.107,1.415,.072),(-.019,s*.194,1.611,.061),(.225,s*.24,1.707,.042),(.273,s*.224,1.795,.019)])
            self.line([(-.018,s*.194,1.625,.043),(-.048,s*.216,1.762,.009)])
            self.line([(-.629,s*.169,1.259,.035),(-.528,s*.252,1.16,.026),(-.671,s*.292,1.037,.019),(-.653,s*.294,.928,.008)])
            self.line([(-.076,s*.135,.674,.108),(-.258,s*.291,.486,.084),(-.447,s*.238,.163,.069),(-.55,s*.253,.102,.087)])
        for i in range(5):self.slab([(.133+.052*i,1.469-.112*i),(.401+.037*i,1.529-.111*i),(.229+.054*i,1.22-.116*i)],.056)
        self.eyes(-.249,.203,1.344,.042)
        self.groove([(-.395,1.376),(-.292,1.429),(-.135,1.404),(.051,1.439)],.204,.02)
        self.scroll(.014,1.245,.204,.088)
    def bird(self):
        self.slab([(-.535,.515),(-.557,1.24),(-.454,1.431),(-.227,1.406),(-.082,.973),(.27,.884),(.52,1.224),(.513,.802),(.36,.497),(.1,.357),(-.263,.321)],.232,b=.047)
        for j in range(4):self.dot(-.472+j*.093,0,1.424+.04*sin(j),.078,.086,.139)
        self.slab([(-.486,1.291),(-.768,1.213),(-.502,1.133)],.087)
        self.dot(-.502,0,1.018,.101,.123,.159)
        self.eyes(-.421,.233,1.258)
        for s in (-1,1):
            self.slab([(-.32,.873),(-.126,.969),(.417,.799),(.061,.548),(-.221,.575)],.08,.225*s)
            self.line([(-.104,s*.109,.51,.084),(-.033,s*.14,.191,.067),(-.211,s*.16,.053,.071)])
            for j in range(3):self.line([(-.22+j*.096,s*.303,.817),(-.113+j*.117,s*.301,.716),(-.044+j*.135,s*.302,.706)],.009,CUT)
        for i in range(4):self.line([(.302,0,.727,.122),(.56,.013*i,1.189,.101),(.645,.052*i,1.468-.068*i,.065),(.463-.126*i,.082*i,1.459-.106*i,.023)])
    def mammal(self,name):
        # 牛、虎、兔、鼠的可见剪影参考 P25_06。其余生肖仅是方便替换的外观推断。
        short=name in '鼠兔猴'
        h={'鼠':.89,'牛':1.107,'虎':1.094,'兔':.999,'羊':1.16,'猴':1.187,'狗':1.173,'猪':.90}[name]
        if short:
            self.slab([(-.395,.052),(-.267,.197),(-.374,h*.8),(-.236,h+.098),(.108,h+.114),(.477,.765),(.542,.297),(.427,.044)],.245,b=.054)
        else:
            self.slab([(-.517,.71),(-.467,1.005),(-.255,h+.079),(.163,1.129),(.488,1.047),(.536,.671),(.361,.445),(-.262,.45)],.253,b=.05)
        for s in (-1,1):
            for j in [-1,1]:
                x=.302*j
                if short and j==1:
                    self.dot(x*.766,s*.191,.365,.331,.154,.369)
                    self.line([(.125,s*.351,.378),(.208,s*.34,.532),(.352,s*.332,.536)],.012,CUT)
                    continue
                knee=.092 if j==1 else .014
                self.slab([(x-.121,.039),(x-.138,.786),(x+.114,.98),(x+.139,.707),(x+.09+knee,.301),(x+.138,.044)],.109,s*.176,b=.023)
                self.slab([(x-.217,.016),(x-.205,.126),(x-.114,.198),(x+.111,.152),(x+.123,.013)],.126,s*.172,b=.019)
                self.line([(x-.086,s*.285,.694),(x-.039+knee,s*.285,.472),(x-.037,s*.285,.216)],.01,CUT)
        self.slab([(-.596,h-.16),(-.629,h+.123),(-.499,h+.251),(-.241,h+.249),(-.103,h+.121),(-.148,h-.153),(-.401,h-.272)],.244,b=.041)
        self.eyes(-.462,.243,h+.074,.033 if name=='鼠' else .041)
        if name=='鼠':
            self.slab([(-.815,h-.089),(-.536,h+.13),(-.409,h-.168)],.115)
            self.dot(-.766,0,h-.079,.052,.076,.062,CUT)
            self.line([(.46,0,.385,.066),(.699,.126,.251,.05),(.631,.306,.106,.033),(.411,.396,.108,.017)])
            for s in (-1,1):
                self.dot(-.203,s*.216,h+.207,.166,.076,.173)
                self.dot(-.212,s*.279,h+.213,.099,.026,.119,CUT)
        else:
            p=.188 if name in '牛猪狗' else .141
            self.dot(-.572,0,h-.081,p,.209,.148)
            self.groove([(-.549,h-.121),(-.477,h-.147),(-.385,h-.116)],.239,.01)
            if name=='猪':
                self.dot(-.722,0,h-.057,.08,.153,.133)
                for s in (-1,1):self.dot(-.797,s*.055,h-.049,.016,.027,.036,CUT)
                self.line([(.477,0,.858),(.67,0,1.041),(.53,.103,1.142),(.461,.13,1.057),(.504,.148,1.008)],.038)
            if name=='兔':
                for s in (-1,1):
                    self.slab([(-.391,h+.135),(-.315,h+.567),(-.151,h+.711),(-.11,h+.584),(-.201,h+.135)],.061,s*.126,b=.018)
                    self.line([(-.306,s*.182,h+.209),(-.275,s*.185,h+.439),(-.211,s*.181,h+.598)],.016,CUT)
                self.dot(.489,0,.283,.159,.18,.152)
            elif name=='猴':
                self.line([(.424,0,.352,.081),(.709,.128,.751,.066),(.607,.13,1.061,.063),(.48,.135,1.103,.059),(.496,.135,.98,.042)])
                for s in (-1,1):self.dot(-.181,.213*s,h+.046,.142,.095,.149)
                self.groove([(-.545,h+.141),(-.407,h+.138),(-.26,h+.174),(-.212,h-.04),(-.327,h-.182)],.245,.012)
            else:
                for s in (-1,1):
                    if name=='狗':self.slab([(-.314,h+.248),(-.051,h+.17),(-.141,h-.213),(-.317,h-.097)],.061,.209*s)
                    elif name=='虎':self.dot(-.251,s*.178,h+.232,.117,.094,.112)
                    else:self.slab([(-.381,h+.174),(-.166,h+.397),(-.103,h+.166)],.061,s*.179)
                if name=='牛':
                    for s in (-1,1):self.line([(-.373,s*.184,h+.139,.087),(-.402,s*.363,h+.195,.073),(-.443,s*.489,h+.338,.051),(-.471,s*.428,h+.458,.013)])
                if name=='羊':
                    for s in (-1,1):
                        self.line([(-.376,.141*s,h+.14,.071),(-.172,.237*s,h+.373,.093),(-.027,.28*s,h+.292,.074),(-.049,.287*s,h+.124,.052),(-.179,.297*s,h+.152,.026)])
                        self.line([(-.546,.031*s,h-.166,.068),(-.519,.011*s,h-.425,.019)])
                if name=='虎':
                    for j in range(4):self.groove([(-.07+.142*j,1.084),(-.012+.142*j,.967),(-.024+.142*j,.824)],.253,.019)
                    self.groove([(-.544,h+.158),(-.375,h+.128),(-.269,h+.191)],.245,.013)
                if name in '狗虎':self.line([(.431,0,.727,.094),(.641,0,.967,.075),(.625,0,1.301,.061),(.449,0,1.427,.042),(.354,0,1.382,.021)])
                if name in '牛羊':self.line([(.467,0,.911,.061),(.599,.07,.624,.039),(.653,.147,.404,.043),(.62,.182,.224,.069)])
        if not short:self.scroll(.039,.695,.253,.135)

def zodiac_arc(col,z):
    finishes()
    c=subgroup('S7.P.zodiac','S7.P │ 十二生肖 · 东侧半圆',col)
    c['排列']='U02 半圆朝向由使用者确认。顺序、半径和步距待实测。'
    c['圆心米']=list(L.CENTER);c['半径估计米']=L.RADIUS
    for i,name,x,y,a in L.seats():
        key=f'S7.P │ {i:02d} {name}'
        p=Mesh()
        for h,w,depth,t,keymat in [(0.,1.61,1.54,.109,BASE),(.109,1.44,1.38,.05,LIP),(.159,1.28,1.231,.363,BASE),(.522,1.33,1.28,.053,'座下阴缝'),(.575,1.535,1.491,.142,LIP),(.717,1.367,1.317,.136,BODY)]:
            p.box(0,0,h,w,depth,t,keymat)
        p.rod((-.646,0,.369),(-.665,0,.369),.052,'座下阴缝',18)
        p.rod((-.665,0,.369),(-.67,0,.369),.037,LIP,18)
        pl=p.finish(key+' · 方座',c,bevel=.016,center=(0,0,0),prop={'生肖':name,'序位估计':i,'方位角':a,'依据':'U02 P25_06 C11，基座分层与姿态估计。'})
        pl.location=(x,y,z+.275);pl.rotation_euler.z=radians(a)
        m=Carving()
        if name=='马':m.horse()
        elif name=='蛇':m.snake()
        elif name=='龙':m.dragon()
        elif name=='鸡':m.bird()
        else:m.mammal(name)
        evidence='P25_06 可见局部，背面、尺寸和刻纹估计。' if i<=7 else 'P25_06 画面外，依同组风格暂拟轮廓。'
        ob=m.finish(key+' · 雕像',c,center=(0,0,0),prop={'动物':name,'外观依据':evidence,'排序':'暂从南到北依生肖顺序，开口向钟楼。'})
        ob.parent=pl;ob.location=(0,0,.846)
        ob.scale=(1.069,1.04,.961) if name=='蛇' else (.923,.923,.966)

