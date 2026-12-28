"""近似复位与自由观察。N01–N03 塔，N09–N15 街口，N16 对照较早的截取画幅。"""
from pathlib import Path
from math import radians,cos,sin
import json
import arc13 as A

regs=json.loads(Path(__file__).with_name('对位13.json').read_text('utf8'))
cases={k:(q['ref'],q['dims'],q['obs'])for k,q in regs.items()}
names={1:'从马蛇之间望钟楼',2:'东南面 · 塔基与三色球座',3:'东北角 · 内池折点与排水',9:'广场向东 · 两组六尊和街口',
       10:'北翼 · 猪到马',11:'南翼 · 蛇到鼠',12:'入口南侧 · 盘蛇与龙',13:'入口北侧 · 羊与马',
       14:'东段内向外 · 盘蛇背面',15:'折臂的猴与胸前带纹的鸡',16:'旧照 · 从马侧看盘蛇'}
def positions():
    vi={}
    def add(i,t,a,b,lens,ref,size=(2080,1560),ev=.32):
        vi[f'N{i:02}']=(t,a,b,lens,size,ref,ev)
    for i,name in names.items():
        key='N%02d'%i
        data=regs[key]
        a,b,lens=data['pose'][:3]
        size=tuple(round(v*(2160/max(data['dims'])))for v in data['dims'])
        add(i,name,a,b,lens,data['ref']+' · 以建筑或座心近似复位，视点未测量',size,.39)
    add(4,'四段弧墙与方折 · 俯视',(-16.,298.5,23.4),(-16.,298.5,5.825),43.7,'F008 F009 · 上方轮廓据斜照估计',(2032,2032))
    add(5,'塔基 · 短工字孔与浮雕',(-9.5,296.2,7.877),(-15.2,298.56,7.286),39.,'F008 F009 · 孔下纹样估计')
    add(6,'北侧球座 · 莲瓣与墙根',(-13.026,304.55,7.471),(-16,302.51,6.499),55.,'F009 · 盘外缘下方刻瓣近看')
    add(7,'钟亭 · 青蓝盘面与浅顶',(-9.22,295.4,14.997),(-16.,298.5,14.503),43.4,'F007 TA28_10 · 静态指针与钟亭顶部')
    add(8,'从北侧看钟楼与弧廊',(-4.585,310.73,13.09),(-16.,298.5,10.284),31.573,'F007 F008 F009 · 三个斜面和廊后高差',(2156,1776))
    add(17,'东街入口与两列浅弧',(-5.52,298.5,15.36),(20.17,298.52,8.167),24.3,'F001 F002 F003 · 朝东看全组',(2320,1444))
    add(18,'生肖广场 · 上北下南',(18.39,298.5,47.69),(18.39,298.5,5.8),30.38,'F001 F007 · 通道位于两组中间',(1456,2112))
    add(19,'蛇 · 侧面折线和前探的头',A.shifted('蛇',-.45,2.13,1.8),A.shifted('蛇',0,0,1.346),52.36,'P25_06 F004 · 侧影及额顶')
    add(20,'蛇 · 背部网纹和颈根',A.shifted('蛇',1.278,-1.546,1.937),A.shifted('蛇',0.,0.,1.363),48.5,'F006 F004 · 折回方向及纹理，纹样数估计')
    for i,n,x,y,a in A.seats():
        side=-1 if n in '猪羊马鸡'else 1
        h=A.CROWNS[n]
        add(20+i,'生肖 '+str(i).zfill(2)+' · '+n,A.shifted(n,-1.984,1.76*side,h*.828+.58),A.shifted(n,0.,0.,h*.515),38.2 if h<1.94 else 35.05,
            ('F003'if i<7 else'F002')+' · 该尊正侧视角，局部及背面为估计',(1576,1856),.45)
    return dict(sorted(vi.items()))

def add(camera,known):
    from mathutils import Quaternion
    for k,(title,a,b,lens,dims,ref,ev) in positions().items():
        ob=camera(k,title,a,b,lens=lens,size=dims,ref=ref)
        ob['曝光补偿EV']=ev
        if k in regs:
            roll,sx,sy=regs[k]['pose'][3:]
            ob.data.shift_x=sx;ob.data.shift_y=sy
            ob.rotation_euler=(ob.rotation_euler.to_quaternion()@Quaternion((0,0,1),radians(roll))).to_euler()
        ob['核查范围']='F 编号为现场补拍索引。姿态、距离、未见面近似重建。'
        hooks={'N16':['Z08','K05'],'N17':['Z10'],'N19':['Z09']}
        if int(k[1:])>20:hooks[k]=['Z%02d'%(int(k[1:])-10)]
        for prev in hooks.get(k,[]):
            past=known.get(prev)
            if not past:continue
            past.location=ob.location;past.rotation_euler=ob.rotation_euler
            for u in ('shift_x','shift_y','lens'):setattr(past.data,u,getattr(ob.data,u))
            for u in ('曝光补偿EV','建议宽','建议高','照片依据','核查范围'):past[u]=ob[u]
            past.name=past.data.name=prev+' · '+title
