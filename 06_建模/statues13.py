"""现场补拍。按座重建两组，保留 Z11–Z22 近景编号；N21–N32 为新对照。"""
from modules import *
from seals13 import Seal,proportions
from study10 import parts
from zodiac7 import finishes,BODY,CUT,EYE,BASE,LIP
import arc13 as A

observed={
'鼠':('小型卧姿','F003','远侧低背、圆耳、头部朝前。按序暂定鼠，尾和腹下未见。'),
'牛':('站姿侧影','F003 P25_06','低背与前垂胸，头向外，四足。角、侧纹和尾待核。'),
'虎':('前足与长尾','F003 P25_06','端坐、前足留空、尾上卷。按顺序判作虎，脸部细节暂拟。'),
'兔':('正面与后侧','F003 F006 P25_06','长耳贴背、方形前胸和两只前足。耳根背纹暂拟。'),
'龙':('正侧与反面','F003 F004 F006 P25_06','方背、折腿、方口、中齿和下颚直纹。口腔深度和齿数估计。'),
'蛇':('正侧与反面','F003 F004 F006 P25_06','上端回旋、双斜折、厚盘体和多边形网纹，头部前探。鳞片衔接和数量暂拟。'),
'马':('正面及侧影','F002 F005 F007 P25_06','直立耳、低头、前腿净空、胸前长刻线及侧方纹。后腿和背面估算。'),
'羊':('侧面与前胸','F002 F005','头侧盘角、垂须、胸前竖纹与整块卧姿。后侧遮挡。'),
'猴':('正面与侧向','F002 F114','两臂向外折举、屈膝和前掌。背部折角与卷尾为估计。'),
'鸡':('正面与侧向','F002 F114','桶状前胸、双带三角纹、垂下肉髯与方形高尾。尾部外侧遮挡。'),
'狗':('前端局部','F002','尖耳、前伸口鼻和低坐后腿。按序暂定狗，前腿被立牌挡住。'),
'猪':('外端侧影','F002','短耳、横背、方唇、四条宽腿。名称和背部纹路暂定。')}

def plinth():
    g=Mesh()
    # 两端较长，座板有薄阴缝。原先加在四面的圆钮没有近照支持。
    for h,w,d,t,m in [(-.009,1.166,.611,.12,'座脚11'),(.111,1.148,.595,.012,BASE),
        (.123,1.023,.493,.501,BASE),(.624,1.062,.518,.023,'座下阴缝'),
        (.647,A.DEPTH,A.WIDTH,.143,'座沿11'),(.79,1.192,.611,.007,'座垫11'),
        (.797,.989,.522,.009,'座脚11'),(.806,*A.TOP,A.H-.806,'座垫11')]:
        g.box(0,0,h,w,d,t,m)
    return g

def zodiac_arc(col,z):
    finishes()
    palette.update({'纹刻11':'767562','刻边11':'c8c6b4','座脚11':'8d8a7b','座沿11':'aaa792','座垫11':'b5b2a1'})
    c=subgroup('S7.P.zodiac','S7.P │ 十二生肖 · 两翼留口',col)
    c['排列']='向东看，北排从猪到马，南排从蛇到鼠。现场两排各六，单体名称和部分姿态仍有推测。'
    c['入口中线']=list(A.CENTER)
    for i,name,x,y,ang in A.seats():
        key=f'S7.P │ {i:02} {name}'
        label,src,note=observed[name];src=('U19 ' if STAGE>=14 else 'U15 ')+src
        g=plinth()
        dest=subgroup(('s7.twin13',i),key+' · '+label,c)
        proxy={'编号':'S7.P','阶段':'v13','生肖':name,'序位估计':i,'方位角':ang,'依据':src,'范围':label,'备注':note,'镜号':f'N{20+i:02}','翼':'南'if i<7 else '北'}
        pl=g.finish(key+' · 方座',dest,bevel=.008,center=(0,0,0),prop=proxy)
        pl.location=(x,y,A.Z);pl.rotation_euler.z=radians(ang)
        m=Seal()
        m.carveh(name)
        proportions(m,name,A.CROWNS[name]-A.H)
        ob=m.finish(key+' · 雕像',dest,center=(0,0,0),prop={'编号':'S7.P','阶段':'v13','动物':name,
             '外观依据':note,'证据范围':label,'出处':src,'排序':'南向北为模型编号。马、蛇之间为街口，位置和全部尺寸均未测量。'})
        if name=='蛇':
            color=ob.data.attributes.new('蛇纹13','FLOAT','POINT')
            color.data.foreach_set('value',m.tint)
            nodes=mat(BODY).node_tree.nodes;link=mat(BODY).node_tree.links.new
            base=nodes.get('Principled BSDF').inputs['Base Color']
            source=base.links[0].from_socket
            attr=nodes.new('ShaderNodeAttribute');attr.attribute_name='蛇纹13';attr.location=(-302,-562)
            mix=nodes.new('ShaderNodeMixRGB');mix.location=(6,222);mix.inputs[2].default_value=(.014,.015,.01,1)
            link(attr.outputs['Fac'],mix.inputs[0]);link(source,mix.inputs[1]);link(mix.outputs[0],base)
        ob.parent=pl;ob.location=(0,0,A.H)
        for o,mesh,topic,estimate in ((ob,m,'生肖本体',note),(pl,g,'长方座','板长、侧厚、位置和旋角由照片估算。')):
            parts['S7.P'].append((o.name,topic,src,estimate,len(mesh.v),len(mesh.f)))
    from court13 import paving
    paving(col,z)
