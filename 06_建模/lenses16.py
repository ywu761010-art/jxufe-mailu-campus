"""北区三教中至与第三食堂"""
from pathlib import Path
from math import radians
import json
rp=Path(__file__).with_name('对位16.json')
regs=json.loads(rp.read_text('utf8')) if rp.exists() else {}
cases={k:(q['ref'],q['dims'],q['obs'])for k,q in regs.items() if q['obs']}
def positions():
    vi={}
    def add(i,title,a,b,lens,ref,sz=(1792,1344),ev=.45):
        key='B%02d'%i
        if key in regs:
            reg=regs[key]
            a,b,lens=reg['pose'][:3]
            sz=tuple(round(v*2016/max(reg['dims'])) for v in reg['dims'])
        vi[key]=title,a,b,lens,sz,ref,ev
    from math import sin,cos
    def p(x,y,a):
        c=cos(radians(a));s=sin(radians(a))
        return lambda u,v,w:(x+c*u-s*v,y+s*u+c*v,w+5.55)
    t=p(55,633,-9)
    s=p(*t(0,-21.66,0)[:2],-9)
    w=p(55,633,-99)
    j=p(*t(10.63,34.62,0)[:2],171)
    m=p(*p(96.036,724.51,-8.6)(-11.6,-15.5,0)[:2],-8.6)
    def e(a):
        return p(179.116+50.378*cos(radians(a)),741.646+50.378*sin(radians(a)),a+90)
    P=(1344,1792);W=(2064,1264)
    def fit(i,title,ref):
        add(i,title,None,None,None,ref,ev=.772 if i in (31,56) else .488)
    add(21,'三教南翼 · 蓝玻璃端墙',s(98.934,-17.8,1.647),s(98.191,1.537,5.506),26.55,'F139',P)
    fit(22,'南翼东端 · 从灰框到蓝玻璃','F141')
    fit(23,'南翼 · 四层格窗和窗帘','F142')
    fit(24,'南翼 · 两翼的进退','F143')
    fit(25,'南翼 · 凹廊侧门','F144')
    add(26,'南翼 · 沿二栋背后小路',s(93.882,-10.22,1.707),s(56.58,-10.078,9.397),28.8,'F140 F143',P)
    fit(27,'三教西面 · 低翼和玻璃塔楼','F145')
    fit(28,'西侧 · 惠优优便利店','F146')
    add(29,'沿街格栅 · 商铺转角',w(-1.399,-8.973,1.71),w(-11.721,-.77,4.062),23.185,'F145 F146',W)
    add(30,'三教 · 西侧连廊与内院',w(-26.239,-46.69,38.494),w(1.433,11.009,8.144),25.47,'F145 G31_07 I01',W)
    fit(31,'北面正门 · 金字门楣','F147')
    add(32,'北面东翼 · 连窗与窄窗',j(-12.679,-20.109,1.768),j(-15.447,-.087,9.821),25.832,'F148')
    add(33,'北面树列 · 坡道与路缘',j(-6.735,-15.797,1.743),j(-30.683,-4.17,8.195),24.11,'F149')
    add(34,'北门 · 台阶和玻璃廊',j(1.402,-11.443,1.68),j(.333,-1.77,3.204),22.11,'F147 TA08_08',W)
    add(35,'北面 · 高翼与门廊',j(-18.82,-26.211,15.387),j(-11.694,.156,9.623),22.081,'F147 F148 F149',W)
    add(36,'三教 · 正俯与两进天井',t(48,6,105.53),t(48,6.123,2),27.88,'I01 OSM M01_06 G31_07',W)
    add(37,'南侧 · 小路与凹廊',s(26.74,-26.761,11.529),s(45.313,1.485,6.84),27.631,'F143 F144 F136',W)
    add(38,'三教 · 宿舍到北门',s(114.85,-53.934,73.342),s(45.163,14.637,6.94),23.124,'F139 F144 I01 G32_07',W)
    fit(39,'中至 · 东端挑廊与竖向体量','F150')
    fit(40,'工商管理学院 · 正门前场','F151')
    add(41,'工商楼前 · 路口与绿篱',m(-12.21,-22.914,1.696),m(15.42,-17.11,6.041),25.51,'F152')
    add(42,'工商楼 · 金字雨棚与台阶',m(-1.71,-18.844,1.73),m(.721,-4.44,3.893),24.96,'F151 G28_07',W)
    add(43,'深灰裙房 · 横向阳台与空调',m(31.071,-20.261,13.18),m(17.17,6.558,16.18),29.64,'F150 F151',P)
    add(44,'中至 · 入口两侧停车与路口',m(-31.074,-51.733,48.511),m(10.879,-1.932,9.51),24.836,'F151 F152 OSM',W)
    fit(45,'第三食堂 · 全景和车棚','F153')
    fit(46,'第三食堂 · 右端外梯','F154')
    l=e(210.19);h=e(262.3)
    add(47,'第三食堂 · 左端屋顶开框',(127.664,703.531,17.61),l(2.21,0,10.146),19.52,'F153',W)
    add(48,'校园超市 · 弧形一层与挑檐',l(11.073,-11.991,1.981),l(2.773,-.47,3.913),26.11,'F153',W)
    add(49,'上层 · 独立小檐和长窗',e(228)(-13.552,-13.321,8.06),e(228)(2.276,0,8.573),31.55,'F153 F154',W)
    add(50,'右端 · 外梯和红色店牌',h(-7.407,-12.236,3.923),h(.917,-2.382,3.169),23.76,'F154',W)
    add(51,'第三食堂 · 车棚与前坪',(115.577,673.462,24.772),(147.38,699.51,6.323),26.721,'F153 F154 I01',W)
    add(52,'第三食堂 · 内外弧关系',(175.59,722.26,101.167),(175.59,722.46,6.811),29.5,'OSM I01 F153 F154',W)
    add(53,'北排 · 教学楼到第三食堂',(221.142,587.924,98.568),(123.34,692.61,14.77),28.252,'F152 F154 M01_06',W)
    add(54,'北区 · 二栋后方到中至大楼',(22.392,501.275,179.341),(118.716,665.91,13.118),30.55,'M01_06 G31_07 I01 F143 F151 F153',(2256,1776))
    f=p(2.022,541.30,-9.888)
    add(55,'二栋和三教 · 东口看两片草地',f(318,57.29,98.71),f(87.184,57.806,.85),128.74,'F136 F137 F138 U22',(1836,2052))
    fit(56,'老子像 · 题名朝横路','F137')
    add(57,'转角 · 像旁回看二栋',f(135.82,54.57,1.721),f(116.104,37.451,6.16),23.239,'F138 F137',P)
    add(58,'西口 · 环岛与砖路收边',f(36.69,31.12,51.786),f(30.517,60.674,.631),31.85,'F134 I01 M01_06 U22',W)
    add(59,'两块草地 · 中径与东口',f(83.046,57.83,141.69),f(83.046,57.961,.27),30.653,'F134 F136 F137 F138 I01 U22',(2460,1204))
    add(60,'东口 · 像前横路与绿篱',f(150.26,44.89,15.951),f(129.988,57.767,1.431),34.777,'F137 F138 U22',W)
    return vi
def add(camera,known):
    from mathutils import Quaternion
    for k,(title,a,b,lens,dims,ref,ev) in positions().items():
        if k in known:raise ValueError(k)
        ob=camera(k,title,a,b,lens=lens,size=dims,ref=ref)
        ob['曝光补偿EV']=ev
        if k in regs:
            roll,sx,sy=regs[k]['pose'][3:]
            ob.data.shift_x=sx;ob.data.shift_y=sy
            ob.rotation_euler=(ob.rotation_euler.to_quaternion()@Quaternion((0,0,1),radians(roll))).to_euler()
        ob['核查范围']='F 为现场照片。标高与画面中未见部分按实景关系估计。'
    if "L16" in known:
        from mathutils import Vector
        c=known['L16']
        a,b,lens,roll,sx,sy=regs["L16"]["pose"]
        c.location=a;c.data.lens=lens;c.data.shift_x=sx;c.data.shift_y=sy
        c.rotation_euler=((Vector(b)-Vector(a)).to_track_quat('-Z','Y')@Quaternion((0,0,1),radians(roll))).to_euler()
        c.name='L16 · 中至 · 深灰门框与入口钢檐'
        for key in ('D18','R08','L17','L21'):
            if key in known:known[key].location+=Vector((4.036,12.51,0))
        a,b,lens,roll,sx,sy=regs['B56']['pose']
        d=known['D45'];d.location=a;d.data.lens=lens;d.data.shift_x=sx;d.data.shift_y=sy
        d.rotation_euler=((Vector(b)-Vector(a)).to_track_quat('-Z','Y')@Quaternion((0,0,1),radians(roll))).to_euler()
        d.name='D45 · 老子像 · 东侧横路看园内'
        d['照片依据']='F137 U22'
        old=known['D47']
        from math import sin,cos
        w=radians(-9.888);x=129.163-80.593;y=57.883-58.392
        old.location+=Vector((x*cos(w)-y*sin(w),x*sin(w)+y*cos(w),0))
        c=known['L14']
        c.name='L14 · 三教 · 南面凹门上方格窗'
        c['照片依据']='F144 · v10 对 P22_23 所在位置的早期推断已撤回'
        a,b,lens,roll,sx,sy=regs["B25"]["pose"]
        c.location=a;c.data.lens=lens;c.data.shift_x=sx;c.data.shift_y=sy-.032
        c.rotation_euler=((Vector(b)-Vector(a)).to_track_quat('-Z','Y')@Quaternion((0,0,1),radians(roll))).to_euler()
