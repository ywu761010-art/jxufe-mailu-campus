"""现场 F007–F009。以 v11 钟楼为底，调整镂孔、线脚、曲墙、铺装及莲瓣球托。"""
from modules import *
from math import tau,acos
import arc13 as A
from study10 import items,newgroups
from clock11 import cx,cy,piece,belt
def prepare():
    u=units['S7.01']
    ids='F007 F008 F009 U15 P21_10 TA28_10 C09_07'
    u.sources+=' F007 F008 F009 U15'
    note='以东面全景和两个斜角实景校正方折、弧心、矮墙薄边、干池铺装与排水槽。四向石托按三种色调，缩短工字孔，重做方基、檐线和浮雕。'
    est='四向球座由两张相邻面照片推断，未现场清点，西面色泽及背墙仍须保留不确定性。色调不能指认材质。盘面只表示拍摄瞬间。'
    u.floors='商铺2层，钟楼含针约11.1米（估）'
    u.note=note+est
    items[u.key].update(ver=13,src=ids,grade='正面及斜角现场照片',obs=note.rstrip('。'),est=est.rstrip('。'),cams='N01 N02 N03 N04 N05 N06 N07 N08')
    for b in u.blocks:
        if b.form=='clock':b.h=.275+(14.157-.275)*.8
    ids='F001 F002 F003 F004 F005 F006 F007 F114 U15 U02 P25_06'
    k='S7.P'
    note='两排各六尊沿浅弧排列，南北排之间留出东街入口。重塑蛇背纹、龙口、猴臂、羊角、鸡尾和另七尊。按近照重定各座长宽、比例、角度与广场石板。'
    est='现场照片可以判断分组与开口，个别动物和完整顺序仍有推断。单侧漏拍的纹样、朝向、埋深和全部尺寸均未测量。'
    items[k].update(ver=13,src=ids,grade='现场分列、入口及正反侧影',obs=note.rstrip('。'),est=est.rstrip('。'),cams=' '.join(f'N{j:02}'for j in range(9,33)))
    n=newgroups[k];n.xy=A.CENTER;n.sources=ids
    palette.update({'w13Joint':'38373a','w13cap':'88817b','w13rim':'736f6f','w13cool':'46494f','slate11':'504e51','ash11':'626065','slab11':'93897b','w13warm':'706c68','w13seam':'38383b',
        'w13ink':'333334','w13white':'e3dbce','w13peach':'c49274','w13smoke':'454444','w13pearl':'ccc4b8',
        'w13earth':'d0ac88','w13petal':'b97758','w13edge':'b7aa9e','w13lip':'b2a596','w13rock':'807970','w13dark':'665f59',
        'w13metal':'665d50','w13blight':'dad4ca','w13relief':'868079','w13light':'e5e4dd'})

def edge(inset=0,n=44):
    rc=A.RC;rad=A.R-inset;corner=A.EDGE-inset
    angle=acos((corner-rc)/rad)
    p=[]
    for u,v in ((1,0),(0,1),(-1,0),(0,-1)):
        for j in range(n+1):
            a=angle*(2*j/n-1)
            x=rc+rad*cos(a);y=rad*sin(a)
            p.append((cx+x*u-y*v,cy+x*v+y*u))
        p.append((cx+corner*(u-v),cy+corner*(u+v)))
    return p

def drain(f,m,x,y,z,rot=0,w=.51,d=.387):
    f=f.sub(x,y,z,rot)
    f.box(m,0,0,0,w,d,.009,'w13dark')
    f.box(m,0,0,.009,w-.029,d-.035,.01,'w13rock')
    for i in range(6):
        for v in (-1,1):f.box(m,(i-2.5)*w/7,v*d*.198,.019,.038,d*.302,.002,'ink11')

def bowl(f,g,i):
    m=['w13smoke','w13white','w13peach','w13earth'][i]
    s=['w13ink','w13pearl','w13petal','w13peach'][i]
    for z,r,h,r2 in [(.31,.319,.034,.319),(.344,.308,.042,.295),(.386,.292,.015,.292),
                     (.401,.279,.027,.244),(.428,.239,.435,.222),(.863,.226,.052,.292),(.915,.294,.089,.398),
                     (1.004,.399,.048,.437),(1.052,.433,.014,.436),(1.066,.443,.021,.432)]:
        f.cyl(g,0,0,z,r,h,m,40,r2)
    for j in range(16):
        sub=f.sub(0,0,0,j*22.5)
        v0=len(g.v)
        for a0 in range(8):
            q=a0/7;h=.9+.152*q
            for b0 in range(9):
                b=(b0-4)/4
                r=.254+.16*q+(.02+.069*sin(q*2.62))*(1-b*b)
                g.v.append(sub.pt(b*(.078*sin(q*2.12)+.005),-r,h+.024*b*b*(1-q)))
        for a0 in range(7):
            for b0 in range(8):
                u=v0+a0*9+b0
                g.face((u,u+1,u+10,u+9),s if b0 in (0,7)else m,True)
    g.ball(*f.pt(0,0,A.BALL_Z),.255,.255,.255,m,36,22,smooth=True)

def basin(u,z):
    f=Frame(cx,cy,z)
    g,t,p,joints,gr=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    p.prism(edge(.076),z+.226,.093,'w13seam','w13cool')
    out=edge(.315,72)
    for k in (0,1):
        for j in range(-9,10):
            a=(cx,cy)[k]+.708*j
            cuts=[]
            for v,q in zip(out,out[1:]+out[:1]):
                if (v[k]<=a<q[k]) or (q[k]<=a<v[k]):
                    cuts.append(v[1-k]+(a-v[k])*(q[1-k]-v[1-k])/(q[k]-v[k]))
            for r,s in zip(sorted(cuts)[::2],sorted(cuts)[1::2]):
                x,y=(a,r)if k==0 else(r,a)
                w,h=(a,s)if k==0 else(s,a)
                p.beam((x,y,z+.319),(w,h,z+.319),.009,.006,'w13seam')
    belt(g,.005,.273,z+.264,.051,'w13Joint')
    belt(g,0,.27,z+.314,.493,'slate11',split=True)
    belt(t,-.024,.291,z+.807,.016,'w13rim')
    belt(t,-.033,.29,z+.823,.018,'w13cap','slab11')
    o=edge(-.001);i=edge(.275)
    for a,(v,q) in enumerate(zip(o,i)):
        if a%46%2 and a%46!=45:continue
        count=2 if a%46 in (44,45)else 1
        end=(a+1)%len(o)
        for s in range(count):
            def between(seq):return tuple(b+(c-b)*s/count for b,c in zip(seq[a],seq[end]))
            x,y=between(o);m,n=between(i)
            joints.cylinder(x,y,z+.313,.007,.494,'w13Joint',6)
            joints.rod((x,y,z+.842),(m,n,z+.842),.0044,'w13rim',6)
    for a,(x,y) in enumerate(((3.081,1.19),(-1.12,3.156),(-3.081,-1.19),(1.12,-3.156))):
        drain(f,gr,x,y,.32,(a%2)*90)
    for a in range(4):
        r=f.sub(0,0,0,a*90)
        drain(r,gr,.08,-6.965,.299,w=.548,d=.524)
        drain(r,gr,-.482,-6.965,.299,w=.548,d=.524)
    layer='01 钟楼 · 曲折围沿'
    piece(u,g,layer,'四段弧墙 │ 深灰立板与方折',.004,'F007 F008 F009','以东南和东北两角推定另一侧转点，墙高约0.45米。')
    piece(u,t,layer,'矮墙 │ 双层薄压顶',.001)
    piece(u,joints,layer,'矮墙 │ 分块石缝')
    piece(u,p,layer,'干池 │ 深灰反光铺地',0,('F009 U19' if STAGE>=14 else 'F009 U15'),'当次现场无积水。留板缝和光泽，不由亮斑推断水面。')
    piece(u,gr,layer,'干池 │ 内外排水篦',.001,'F009','近端可见，另一侧数量和位置按对称推定。')
    for idx,txt in enumerate(('南 · 青灰','东 · 乳白','北 · 杏色','西 · 浅暖色（推断）')):
        b=Mesh();bowl(f.sub(0,0,0,idx*90).sub(0,-A.BALL),b,idx)
        piece(u,b,layer,'石球和莲瓣托 │ '+txt,0,'F008 F009','照片清楚显示三色，另侧远球按视线推定。未以清点确认总数。')

def pedestal(F,u):
    g,t,h,lip,deco=(Mesh()for j in range(5))
    layer='02 塔基 · 通口及石身'
    # 内方基、压条及错缝。正面斜照中的压条仅宽于砌体一块窄边。
    for b,w,dh,m in [(.26,3.499,.282,'ashlar11'),(.542,3.501,.247,'silver11'),(.789,3.512,.049,'w13dark'),(.838,3.71,.172,'half11')]:
        F.box(h,0,0,b,w,w,dh,m)
    F.box(g,0,0,1.01,3.321,3.321,.76,'silver11')
    for lo,high,space in [(1.77,1.936,.199),(1.936,2.234,.093),(2.234,2.501,.093),(2.501,2.655,.199)]:
        for a in (-1,1):
            for b in (-1,1):
                r=1.66
                F.box(g,a*(r+space)/2,b*(r+space)/2,lo,r-space,r-space,high-lo,'block11')
    for i in range(4):
        f=F.sub(0,0,0,i*90)
        for j,(z,w,dh,bars) in enumerate(((.542,1.751,.245,[-1.205,-.348,.645,1.4]),(.837,1.858,.173,[-.924,.146,1.132]),
                     (1.011,1.661,.318,[-.833,0,.834]),(1.327,1.661,.327,[-1.244,-.439,.431,1.212]),
                     (1.652,1.661,.31,[-.93,.931]),(1.966,1.661,.323,[-1.307,-.493,.553,1.326]),(2.288,1.661,.32,[-1.009,1.004]))):
            if j<=3:f.box(t,0,-w,z,w*2,.009,.012,'joint11')
            else:
                for s in (-1,1):
                    start=.236 if j==4 else .097
                    f.box(t,s*(w+start)/2,-w,z,w-start,.009,.011,'joint11')
            for v in bars:f.box(t,v,-w,z,.011,.009,dh,'joint11')
        # 塔脚各面可见小块凸饰。按受光轮廓作立体浮雕，遮挡面不作题材认定。
        f.box(deco,0,-1.671,1.335,.435,.061,.409,'light11')
        for j in range(21):
            a=tau*j/21
            f.rod(deco,(.101*cos(a),-1.747,1.53+.098*sin(a)),(.215*cos(a+.19),-1.717,1.53+.208*sin(a+.19)),.023,'w13relief',8,.012)
        deco.ball(*f.pt(0,-1.745,1.536),.142,.104,.142,'key11',18,10,smooth=True)
        for t0 in [-1,1]:
            deco.ball(*f.pt(t0*.069,-1.83,1.562),.032,.024,.025,'w13relief',10,6,smooth=True)
            f.rod(deco,(.118*t0,-1.749,1.635),(.022*t0,-1.848,1.589),.023,'key11',8)
        f.rod(deco,(0,-1.82,1.543),(0,-1.89,1.53),.055,'w13relief',13,.06)
        f.rod(deco,(0,-1.888,1.53),(0,-1.895,1.53),.035,'w13dark',13)
    for z,w,dh,matkey in [(2.655,3.361,.037,'w13dark'),(2.692,3.405,.023,'damp11'),(2.715,3.453,.026,'w13rock'),(2.741,3.489,.043,'damp11'),(2.784,3.544,.049,'light11'),(2.833,3.537,.016,'block11')]:
        F.box(lip,0,0,z,w,w,dh,matkey)
    piece(u,h,layer,'方台 │ 内缩石座及单层横边',.004,'F009')
    piece(u,g,layer,'四向塔脚 │ 短工字形真孔',.002,'F007 F008 F009','正面与侧面见孔，暗处按互通近似。内部未核。')
    piece(u,t,layer,'基石 │ 石块缝与分层',.001)
    piece(u,lip,layer,'挑檐 │ 深浅交替压条',.008)
    piece(u,deco,layer,'工形孔下 │ 浮雕小像',0,'F008 F009','迎光面的放射纹和凸口可见，图案与其他面暂拟。')
def finish():
    for k,r in [('w13cool',.183),('w13cap',.228),('slab11',.22),('slate11',.306),('w13peach',.347),('w13smoke',.39),('w13white',.449),('window11',.187),('windowlit11',.164)]:
        if k in materials:
            bs=materials[k].node_tree.nodes.get('Principled BSDF')
            bs.inputs['Roughness'].default_value=r
            if k in ['window11','windowlit11']:bs.inputs['Emission Strength'].default_value=.127

def paving(col,z):
    # 东街口自红砖转为灰石，石板区贯通两列之间。F004、F005 及 F007 中同一检查井用作视点约束。
    from study10 import parts
    palette.update({'广场灰一':'a8a5a2','广场灰二':'a19f9c','广场灰三':'a6a4a0','广场灰四':'aaa7a4',
                    '带石13':'595959','沿缝13':'53504e','浅点13':'aaaaa5','暗铁13':'3f4241','铁棕13':'5c5a56'})
    mats=['广场灰一','广场灰二','广场灰三','广场灰四']
    rng=random.Random(1307)
    a=Mesh();b=Mesh();c=Mesh()
    x0,x1=13.7,26.991
    y0,y1=282.12,314.88
    a.box((x0+x1)*.5,(y0+y1)*.5,5.828,x1-x0,y1-y0,.035,'沿缝13')
    for i in range(22):
        for j in range(54):
            x=x0+(x1-x0)*(i+.5)/22;y=y0+(y1-y0)*(j+.5)/54
            u=(x1-x0)/44-.0023;v=(y1-y0)/108-.0023
            a.quad((x-u,y-v,A.Z),(x+u,y-v,A.Z),(x+u,y+v,A.Z),(x-u,y+v,A.Z),rng.choice(mats))
    for i in range(4):
        b.box(x0+.091+i*4.334,298.5,A.Z-.004,.157,32.752,.007,'带石13')
    for j in range(-4,5):
        b.box((x0+x1)*.5,298.5+j*3.932,A.Z-.004,x1-x0,.152,.008,'带石13')
    x,y=A.CENTER[0]-.889,A.CENTER[1]+.52
    for h,r,d,m in [(0,.36,.008,'暗铁13'),(.008,.338,.004,'铁棕13'),(.012,.315,.005,'暗铁13'),(.017,.292,.005,'铁棕13')]:
        c.cylinder(x,y,A.Z+h,r,d,m,56)
    for i in range(-7,8):
        for j in range(-7,8):
            if (i*i+j*j)<51:c.box(x+i*.037,y+j*.037,A.Z+.021,.021,.021,.003,'暗铁13',45)
    for xx in (-.298,.298):
        for yy in (-.298,.298):c.box(x+xx,y+yy,A.Z+.002,.031,.031,.004,'浅点13')
    for i,(g,k)in enumerate([(a,'东街口灰石板'),(b,'纵横深灰石带'),(c,'两组之间的圆井盖')]):
        src='F001 F002 F003 F004 F005 F007'
        note='按交界关系和透视估计板幅、边界与井位。'
        ob=g.finish('S7.P │ '+k,col,prop={'编号':'S7.P','阶段':'v13','参考':src,'估算':note})
        parts['S7.P'].append((ob.name,'入口铺地',src,note,len(g.v),len(g.f)))
