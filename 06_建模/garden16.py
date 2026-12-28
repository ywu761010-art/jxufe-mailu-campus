"""二栋与三教之间的两块草坪。
东西方向沿两排楼，截去 OSM 中心线入车道的尾段。原始坐标文件保留供比对。
"""
from math import hypot
# 西端收至问鼎环岛外侧人行带。前两点的小转角顺接路缘法向。
WEST=[(32.614,599.648),(34.885,598.195),(40.03,597.252)]
EAST=(159.464,572.579)
U,V=129.163,57.883
def line(k,p):
    if k=='三教南路':return WEST+list(p[1:])
    if k=='三教南园东口':return list(p[:-1])+[EAST]
    return p
def declare():
    from fieldtools15 import stage,spot
    from quarter15 import axis
    for key,xy,src,seen,est,cams in [
       ('R60',(U,V),'F134 F136 F137 F138','按标注将老子像连座和两侧树篱移到东端横路内侧。题字面朝东端横路，背对园内。中间横径和路边保持净空',
         '用户在模型图上指明区域和朝向，离路缘距离按正面草地推估。背面衣褶、手指和小字未核','B55 B56 B57 B59 B60 D44 D45 D46 D47 D48'),
       ('R46',(88,48),'F132 F133 F134 F135 F136 F138','灰红砖止于草坪外框，接入浅灰石路。修正砖路侵入环岛及路口的白色缺角，保留两条长边和中径',
         '西口转接按既有地图和模型人行带修顺，现场走向、路宽与景观树位置估计','B55 B57 B58 B59 B60 D40 D42 D43 D44 D46 D48')]:
        u=stage.newgroups[key]
        u.xy=axis.xy(*xy)
        u.sources=src+' U21 U22 I01 OSM'
        stage.items[key].update(ver=16,src=u.sources,obs=seen,est=est,cams=cams,grade='用户圈定与现场对向照片')
    spot('R61','N2','三教南园东口',(152.41,573.77),5.55,'U22 F137 F138 OSM I01',
        '从雕像前横路到北区宿舍东路的接驳。收至人行带，撤下压在路侧草地上的早期假设斑马线',
        '原路网只给中心线，现场铺装收口未拍全，灰石转接为估算','B55 B56 B57 B59 B60',16,'原图标注与地图接缝')
def links(axis):
    from fieldtools15 import Mesh,stage,piece,Frame,degrees,atan2
    for k,p,src in [('R46',WEST+[(53.727,595.109)],'OSM 1171556671 U22 I01'),
                    ('R61',[(145.356,574.961),EAST],'OSM 1171556673 U22 I01')]:
        w=4.65 if k=='R46' else 4.43
        g=Mesh()
        # 顺刷人行带。砖区收在短边，接驳改用浅石，横缝不越过路缘。
        h=5.55+.129
        g.stripe(p,w,h,'paving15',.145)
        for i,((x,y),(a,b))in enumerate(zip(p,p[1:])):
            f=Frame(x,y,h,degrees(atan2(b-y,a-x)))
            d=hypot(a-x,b-y)
            lo=2.506 if k=='R61' else (1.034 if not i else .425)
            hi=d-(2.532 if k=='R46'and i==len(p)-2 else .527)
            if hi-lo<.28:continue
            for r in range(round((hi-lo)/.912)+1):
                f.box(g,min(hi,lo+r*.912),0,0,.019,w-.108,.003,'grey15')
            for j in (-1,0,1):
                f.box(g,(lo+hi)*.5,j*1.11,0,hi-lo,.019,.003,'grey15')
        piece(stage.newgroups[k],g,'04 人行道收边','外环接驳' if k=='R46'else'东口石路',0,src,
              '校正模型中跨入车行道的问题。末端铺法、转折和缝宽未测。')
def ledger(rows):
    import json
    for row in rows:
        k=row['项目名']
        if k not in ('三教南路','三教南园东口'):continue
        p=line(k,json.loads(row['中心线XY米']))
        row.update(起X=p[0][0],起Y=p[0][1],止X=p[-1][0],止Y=p[-1][1],
                   折线长m=round(sum(hypot(x-a,y-b)for (x,y),(a,b)in zip(p,p[1:])),2),
                   中心线XY米=json.dumps(p,separators=(',',':')))
